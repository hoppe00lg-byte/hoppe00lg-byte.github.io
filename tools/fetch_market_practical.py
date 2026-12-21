#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""시황판 실무 지표 — 중국 엔지니어링 플라스틱 현물(SunSirs) + 100ppi 8대 산업 등락률 갱신.

  python3 tools/fetch_market_practical.py            # 갱신 후 4개국어 페이지 재생성
  python3 tools/fetch_market_practical.py --dry-run  # 값만 확인

· SunSirs(生意社) 공개 표(`sectors-15.html`)의 일간·주간·월간 값을 읽어
  data/market-practical.json 의 PC·ABS·PA6·PA66 가격과 변동률을 갱신합니다.
· ABS 월간 변동률은 SunSirs 100대 표에 없어 100ppi ABS 기준가(11/1 대비)를 그대로 둡니다.
· POM·PBT는 SunSirs 지수가 아니라 隆众资讯(MySteel) 공개 시세라 자동 갱신하지 않고
  마지막 확인값과 기준일을 유지합니다(값을 지어내지 않음).
· 관세청 HS 단가·나프타·BDI도 자동 갱신 대상이 아닙니다(월간/일간 별도 확인).
· 100ppi(`https://www.100ppi.com/ppi/`) 8대 산업: /ppi/ 첫 화면의 산업 목록·링크와
  각 산업 일일 등락률 표(같은 사이트 大宗榜 일간 상세)를 읽어
  `chinaIndustry`(산업별 상승·하락 상위 품목과 100ppi 상세 링크)를 갱신합니다.
  기존 시황판에 이미 있는 품목(PC·ABS·PP·LLDPE·PVC·나프타 등)은 표에서 빼고,
  실패한 산업은 이전 확정값을 그대로 둡니다(추정 금지).
"""
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DATA_PATH = os.path.join(ROOT, "data", "market-practical.json")
URL = "https://www.sunsirs.com/uk/sectors-15.html"
URL100 = "https://www.sunsirs.com/uk/sdetail.html"
PPI_INDEX = "https://www.100ppi.com/ppi/"
PPI_DAY = "https://top.100ppi.com/zdb/detail-day---{n}.html"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

ROW = re.compile(
    r'<td><a href="prodetail-\d+\.html">([^<]+)</a></td>.*?'
    r'<td[^>]*>([\d,\.]+)</td>.*?<td[^>]*>([\d,\.]+)</td>.*?'
    r'<td[^>]*>(-?[\d\.]+)%</td>', re.S)

# 시황판(market.html)에 이미 들어 있는 품목 — 8대 산업 표에서 중복 제외합니다.
EXCLUDED = {
    "PC", "ABS", "PA6", "PA66", "POM", "PBT", "PMMA",
    "PP(拉丝)", "PP(纤维)", "PP(注塑)", "PP(共聚)", "聚丙烯",
    "LLDPE", "LDPE", "HDPE", "PVC",
    "石脑油", "乙烯", "丙烯", "苯乙烯", "纯苯", "甲苯", "甲醇", "乙二醇", "PTA",
    "WTI原油", "Brent原油", "液化天然气",
    "铜", "铝", "锌", "铅", "镍", "锡", "黄金", "白银",
    "玉米", "小麦", "大豆",
}

UNIT_MAP = {"元/吨": "CNY/t", "元/千克": "CNY/kg", "元/公斤": "CNY/kg",
            "美元/吨": "USD/t", "美元/千克": "USD/kg"}

HW_COOKIE = {"token": None}


def _open(url, referer="https://www.100ppi.com/"):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9",
        "Referer": referer,
        **({"Cookie": "HW_CHECK=" + HW_COOKIE["token"]} if HW_COOKIE["token"] else {}),
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "ignore")


def fetch100(url, referer="https://www.100ppi.com/"):
    """100ppi 는 쿠키 확인(HW_CHECK) 페이지를 한 번 거칩니다. 토큰을 받아 다시 요청합니다."""
    html = _open(url, referer)
    if "HW_CHECK" in html and "location.href" in html:
        m = re.search(r'var _0x2\s*=\s*"([0-9a-f]+)"', html)
        if not m:
            raise RuntimeError("100ppi 쿠키 토큰을 찾지 못했습니다: " + url)
        HW_COOKIE["token"] = m.group(1)
        html = _open(url, referer)
    return html


def fetch(url=URL):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.sunsirs.com/uk/",
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "ignore")


def parse(html):
    i_d = html.find("Spot Price: Daily")
    i_w = html.find("Spot Price: Weekly")
    i_m = html.find("Spot Price: Monthly")
    if min(i_d, i_w, i_m) < 0:
        raise SystemExit("SunSirs 표 구분을 찾지 못했습니다.")
    daily = {m.group(1).strip(): (float(m.group(3).replace(",", "")), float(m.group(4)))
             for m in ROW.finditer(html[i_d:i_w])}
    weekly = {m.group(1).strip(): float(m.group(4)) for m in ROW.finditer(html[i_w:i_m])}
    monthly = {m.group(1).strip(): float(m.group(4)) for m in ROW.finditer(html[i_m:])}
    d = re.search(r"Price Chart\s*-\s*(\d{2})/(\d{2})/(\d{4})", html)
    date = f"{d.group(3)}-{d.group(2)}-{d.group(1)}" if d else None
    return daily, weekly, monthly, date


# --------------------------------------------------------------- 100ppi 8대 산업
def pi(text):
    text = re.sub(r"<[^>]+>", "", text).replace("\n", " ").strip()
    return re.sub(r"\s+", " ", text)


def norm_price(raw):
    try:
        return f"{float(raw.replace(',', '')):,.2f}"
    except ValueError:
        return raw.strip()


def parse_ppi_index(html):
    """`/ppi/` 첫 화면: 산업 8개(이름·산업별 목록 링크)와 기준일."""
    m = re.search(r'<div class="mulu">.*?<span>\s*(\d{4}-\d{2}-\d{2})\s*</span>', html, re.S)
    date = m.group(1) if m else None
    cats = []
    for cm in re.finditer(r'<div class="catetitle">\s*<a href="(https://www\.100ppi\.com/mprice/mlist-1-(\d+)-1\.html)"[^>]*>([^<]+)</a>\s*</div>(.*?)</div>', html, re.S):
        url, num, name, rest = cm.group(1), int(cm.group(2)), cm.group(3).strip(), cm.group(4)
        week = []
        for r in re.finditer(r'<li class="cbc1">([^<]+)</li><li class="cbc2">([^<]*)</li><li class="cbc3[^"]*">([^<]*)</li>', rest):
            week.append({"name": r.group(1).strip(), "price": norm_price(r.group(2)),
                         "week": float(r.group(3).replace("%", "").replace("+", ""))})
        cats.append({"zh": name, "num": num, "listUrl": url, "week": week})
    if len(cats) < 8:
        raise RuntimeError(f"100ppi /ppi/ 산업 목록을 8개 찾지 못했습니다(찾은 수 {len(cats)}).")
    return date, cats[:8]


def parse_industry_day(html):
    """大宗榜 일간 상세: 기준일·상승/하락/보합 수·평균 등락률·전 품목(링크 포함)."""
    t = re.search(r"<title>([^<]*?)大宗榜\((\d{4})年(\d{1,2})月(\d{1,2})日\)", html)
    if not t:
        raise RuntimeError("일일 등락률 표의 제목/기준일을 찾지 못했습니다.")
    date = f"{t.group(2)}-{int(t.group(3)):02d}-{int(t.group(4)):02d}"
    up = re.search(r'环比上升的商品共(\d+)种', html)
    down = re.search(r'环比下降的商品共有?(\d+)种', html)
    flat = re.search(r'"title": "平", "value": "(\d+)"', html)
    avg = re.search(r'本日均涨跌幅为<span[^>]*>([+\-]?[\d\.]+)%</span>', html)
    start = html.find("<b>商品</b>")
    start = html.rfind("<table", 0, start)
    end = html.find("</table>", start)
    rows = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", html[start:end], re.S):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        if len(cells) < 6:
            continue
        a = re.search(r'href="(https://www\.100ppi\.com/vane/detail-\d+\.html)"[^>]*>([^<]+)<', cells[0])
        if not a:
            continue
        try:
            day = float(pi(cells[5]).replace("%", "").replace("+", ""))
        except ValueError:
            continue
        rows.append({
            "name": pi(cells[0]),
            "url": a.group(1),
            "price": norm_price(pi(cells[3])),
            "unit": UNIT_MAP.get(pi(cells[4]), pi(cells[4])),
            "day": day,
        })
    return {
        "date": date,
        "total": len(rows),
        "up": int(up.group(1)) if up else None,
        "down": int(down.group(1)) if down else None,
        "flat": int(flat.group(1)) if flat else None,
        "avg": float(avg.group(1)) if avg else None,
        "items": rows,
    }


def pick_movers(items, n=4):
    kept = [i for i in items if i["name"] not in EXCLUDED]
    gain = sorted([i for i in kept if i["day"] > 0], key=lambda i: -i["day"])[:n]
    lose = sorted([i for i in kept if i["day"] < 0], key=lambda i: i["day"])[:n]
    return gain, lose


def update_industry(data):
    """100ppi 8대 산업 등락률. 실패한 산업은 이전 값을 유지합니다."""
    prev = {i.get("zh"): i for i in (data.get("chinaIndustry") or {}).get("industries", [])}
    prev_ov = {i.get("name"): i for i in (data.get("chinaIndustry") or {}).get("overlaps", [])}
    html = fetch100(PPI_INDEX)
    index_date, cats = parse_ppi_index(html)
    out, ov_seen, ok = [], {}, 0
    for c in cats:
        try:
            d = parse_industry_day(fetch100(PPI_DAY.format(n=c["num"]), "https://top.100ppi.com/"))
        except Exception as e:  # 산업 하나가 막히면 그 산업만 이전 값 유지
            print(f"  ! {c['zh']} 일일 등락률 수집 실패: {e} — 이전 값 유지")
            if c["zh"] in prev:
                out.append(prev[c["zh"]])
            else:
                out.append({"zh": c["zh"], "listUrl": c["listUrl"], "week": c["week"],
                            "dailyUrl": PPI_DAY.format(n=c["num"]), "date": None,
                            "total": None, "up": None, "down": None, "flat": None,
                            "avg": None, "gainers": [], "losers": []})
            continue
        for it in d["items"]:
            if it["name"] in EXCLUDED and it["name"] not in ov_seen:
                ov_seen[it["name"]] = dict(it, sector=c["zh"], sectorUrl=PPI_DAY.format(n=c["num"]), date=d["date"])
        gain, lose = pick_movers(d["items"])
        if not gain and not lose:
            if c["zh"] in prev:
                out.append(prev[c["zh"]])
            continue
        ok += 1
        out.append({
            "zh": c["zh"],
            "listUrl": c["listUrl"],
            "dailyUrl": PPI_DAY.format(n=c["num"]),
            "date": d["date"],
            "total": d["total"],
            "up": d["up"], "down": d["down"], "flat": d["flat"], "avg": d["avg"],
            "gainers": gain, "losers": lose,
            "week": c["week"],
        })
        print(f"  {c['zh']}: {d['date']} 상승 {d['up']}·하락 {d['down']}·평균 {d['avg']}% "
              f"→ 상위 {len(gain)}+{len(lose)}종")
    if not ok:
        raise RuntimeError("8대 산업 일일 등락률을 하나도 받지 못했습니다.")
    overlaps = [ov_seen[n] for n in sorted(ov_seen, key=lambda n: (ov_seen[n]["sector"], n))]
    if not overlaps:  # 오늘 표에 겹치는 품목이 하나도 없으면 이전 값을 유지합니다.
        overlaps = [prev_ov[n] for n in sorted(prev_ov, key=lambda n: (prev_ov[n].get("sector", ""), n))]
    # 기준일은 산업별 일일 등락률 표(大宗榜)의 날짜를 우선합니다. /ppi/ 첫 화면의 날짜는
    # 7일 등락 목록이 주말에도 갱신돼 일일 표와 어긋날 수 있습니다(2026-12-21 확인: 12-20).
    day_dates = [i.get("date") or "" for i in out]
    data["chinaIndustry"] = {
        "asOf": (max(day_dates) if any(day_dates) else None) or index_date or None,
        "sourceUrl": PPI_INDEX,
        "excluded": sorted(EXCLUDED),
        "industries": out,
        "overlaps": overlaps,
    }
    return ok


def main():
    dry = "--dry-run" in sys.argv
    data = json.load(open(DATA_PATH, encoding="utf-8"))
    html = fetch(URL)
    daily, weekly, monthly, date = parse(html)
    # ABS is not in the sector table; the top-100 table carries it.
    top = fetch(URL100)
    m = re.search(r'<td><a href="prodetail-713\.html"[^>]*>ABS</a></td>.*?<td[^>]*>([\d,\.]+)</td>.*?'
                  r'<td[^>]*>([\d,\.]+)</td>.*?<td[^>]*>(?:<font[^>]*>)?(-?[\d\.]+)%', top, re.S)
    if m:
        daily["ABS"] = (float(m.group(2).replace(",", "")), float(m.group(3)))
    if not date:
        d = re.search(r'Price Chart\s*-\s*(\d{2})/(\d{2})/(\d{4})', top)
        date = f"{d.group(3)}-{d.group(2)}-{d.group(1)}" if d else None
    keymap = {"pc": "PC", "abs": "ABS", "pa6": "PA6", "pa66": "PA66"}
    changed = []
    for item in data["china"]["items"]:
        key = keymap.get(item["id"])
        if not key or key not in daily:
            continue
        price, day = daily[key]
        item["price"] = f"{price:,.2f}"
        item["day"] = day
        if key in weekly:
            item["week"] = weekly[key]
        if key in monthly and item["id"] != "abs":
            item["month"] = monthly[key]
        if date:
            item["date"] = date
        changed.append((item["id"], item["price"], day, item.get("week"), item.get("month"), item.get("date")))
    if date:
        data["china"]["asOf"] = date
    data["updatedAt"] = (date or data["updatedAt"][:10]) + "T11:10:00+09:00"
    for c in changed:
        print(c)
    print("— 100ppi 8대 산업")
    n_ok = update_industry(data)
    print(f"  8대 산업 {n_ok}/8개 산업 갱신")
    if dry:
        return
    text = json.dumps(data, ensure_ascii=False, indent=2)
    # keep the 10-month rows on one line so diffs stay small
    text = re.sub(r'\[\s*\n\s*("\d{4}-\d{2}"),\s*\n\s*(\d+),\s*\n\s*(\d+),\s*\n\s*(\d+),\s*\n\s*(\d+)\s*\n\s*\]',
                  r'[\1, \2, \3, \4, \5]', text)
    open(DATA_PATH, "w", encoding="utf-8").write(text + "\n")
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_market_practical.py")], check=True)


if __name__ == "__main__":
    main()
