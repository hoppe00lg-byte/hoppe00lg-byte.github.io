#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 주간 원자재·환율 시황 발행 (한국어 단독)."""
import json, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build, build_archive_pages, build_sitemap_page, structured_data, i18n_pages

AID = "weekly-commodities-2026-12-14"
DATE = "2026-12-14"

body = open(os.path.join(ROOT, "_wc1214_body.md"), encoding="utf-8").read().rstrip() + "\n"

entry = {
    "id": AID,
    "category": "trade",
    "title": "브렌트 84.77달러(−7.5%)·WTI 77.20달러 — 유가 급락에 나프타만 +1.0%, 중국 알루미늄 18개월 최저",
    "deck": "이란 완화 기대와 연준 인상이 겹쳐 유가가 8월 이후 최저로 밀렸는데, 12월 구매가 끝난 나프타는 819.67달러로 올랐다. 중국 알루미늄은 20,190위안(−8.0%)으로 18개월 최저, LME 구리는 0.8%만 내렸다. 원·달러 고시는 1,319.60원, 서울 종가는 1,327.70원이다.",
    "date": DATE,
    "sample": False,
    "author": "인사이트 브리프 편집실",
    "authorRole": "무역·원자재팀",
    "publishedAt": "2026-12-14T07:30:00+09:00",
    "updatedAt": "2026-12-14T07:30:00+09:00",
    "readMinutes": 9,
    "tags": ["원자재시황", "주간리포트", "브렌트유", "나프타", "알루미늄", "구리", "SHFE", "재생원자재", "원달러", "SCFI", "IEA"],
    "views": 0,
    "featured": False,
    "locales": ["ko"],
    "lang": "ko",
    "cover": {"label": "WEEKLY MARKET 07", "word": "DIVERGENCE"},
    "coverImage": f"assets/img/articles/{AID}.jpg",
    "summary": [
        "브렌트 2월물 91.63→84.77달러(−7.49%), WTI 1월물 83.15→77.20달러(−7.16%), 두바이 84.61→79.10달러(−6.51%)다. 이스라엘 정권 교체와 미 하원의 대이란 제한 결의, 미국 원유 재고 5주 연속 증가(4억2,455만 배럴), IEA의 2027년 과잉 250만 b/d 전망이 겹쳤다.",
        "나프타 CFR Japan은 811.75→819.67달러(+0.98%)로 역방향이고 에틸렌 CFR 동북아는 1,195→1,130달러(−5.4%)다. 중국 PP는 10,150위안 보합, LLDPE −2.99%·LDPE −4.33%, EG −5.86%·PTA −3.96%, PA6 +1.76%다.",
        "LME 구리 12,007달러(−0.82%) vs 중국 구리 −4.04%, 중국 알루미늄 20,190위안(−7.96%, 2025년 6월 이후 최저), SHFE 구리 재고 40,060톤(+33.5%). 금 −1.65%·은 −5.21%, 원·달러 고시 1,319.60원, BDI 3,247(−1.55%)·SCFI 3,715.63(+3.03%)다.",
    ],
    "body": body,
    "sources": [
        {"name": "브렌트 2월물 84.77달러·주간 −7.49%",
         "url": "https://www.morningstar.com/news/dow-jones/202612116081/front-month-ice-brent-crude-fell-749-this-week-to-settle-at-8477-data-talk",
         "note": "Dow Jones Market Data, 2026-12-11 · 12/4 91.63 → 12/11 84.77달러, 11/6 주간 이후 최대 낙폭"},
        {"name": "WTI 1월물 77.20달러·주간 −7.16%",
         "url": "https://www.morningstar.com/news/dow-jones/202612115984/front-month-nymex-crude-fell-716-this-week-to-settle-at-7720-data-talk",
         "note": "Dow Jones Market Data, 2026-12-11 · 12/4 83.15 → 77.20달러"},
        {"name": "유가 급락 — 이란 완화 기대·재고 증가",
         "url": "https://www.cnbc.com/2026/12/11/oil-price-today-wti-brent.html",
         "note": "CNBC/Reuters, 2026-12-11 · 브렌트 −6.00%·WTI −5.75%, 8월 이후 최저"},
        {"name": "EIA 주간 석유재고(12/9)",
         "url": "https://www.goodman-macro.com/en/articles/20261210-oil/",
         "note": "EIA, 2026-12-09 · 원유 +236만 배럴, 5주 연속 증가, 4억2,455만 배럴, 정제가동률 97.7%"},
        {"name": "IEA 월간보고서 — 2027년 과잉 250만 b/d",
         "url": "https://www.iea.org/reports/oil-market-report-december-2026",
         "note": "IEA, 2026-12-11 · 2027년 공급 1억690만 b/d, 11월 공급 −230만 b/d, 4분기 수요 −270만 b/d"},
        {"name": "나프타 CFR Japan 819.67달러(12/11 평가)",
         "url": "https://commodityscope.com/markets/naphtha-japan-cfr",
         "note": "CommodityScope, 2026-12-11 · 12/4 811.75 → 819.67달러(+0.98%), 싱가포르 FOB 85.82달러(−1.90%)"},
        {"name": "중국 SunSirs 49주(12/7~12/11)",
         "url": "https://top.100ppi.com/sunsirs/detail-week---1.html",
         "note": "SunSirs, 2026-12-11 · 상승 49·하락 93·보합 83, 평균 −0.46%, PP 10,150위안 보합"},
        {"name": "중국 알루미늄 20,180위안·2025년 6월 이후 최저",
         "url": "https://news.metal.com/newscontent/ZIXWJLT3QGH6OQDZE5GKQCQIMU7ANKXIDSWFIAA-china-aluminum-hits-18-month-low-after-fed-move-off-season",
         "note": "SMM, 2026-12-11 · A00 20,180위안, 8거래일 연속 하락, 사회재고 43만 톤(−5,000톤)"},
        {"name": "SHFE 구리 재고 40,060톤(+10,057)·워런트 11,280톤",
         "url": "https://www.shfe.com.cn/data/tradedata/future/stockdata/weeklystock_20261211/EN/shfe/cu.html",
         "note": "SHFE 주간재고, 2026-12-11 · 12/4 30,003톤에서 증가"},
        {"name": "양산 구리 프리미엄 주간 평균 425달러",
         "url": "https://news.metal.com/newscontent/B7E3IF6IMMJOIA5EHBZLPCPX3QO4HOMDFJSHIOQ-imported-copper-premiums-remain-firm-with-attention-on-subsequent-replenishment-from-ex-china-returning-cargoes-smm-yangshan-copper-weekly-review",
         "note": "SMM, 2026-12-10 · 워런트 370~480달러, 평균 425달러, 본드 재고 1만1,500톤"},
        {"name": "LME 공식가(12/11) — 구리 현물 12,007·알루미늄 2,975달러",
         "url": "https://www.westmetall.com/en/markdaten.php?action=show_table&field=DEL_high",
         "note": "Westmetall/LME, 2026-12-11 · 3개월 구리 12,055.50·알루미늄 2,757달러, 재고 구리 332,850톤"},
        {"name": "금 3,731.87달러·은 43.83달러 — 주간 −1.65%·−5.21%",
         "url": "https://www.canadianminingreport.com/blog/gold-weekly-wrap-for-december-7-to-11-a-1-5-weekly-loss-a-fed-day-jump-and-a-friday-rebound",
         "note": "MetalCharts/Kitco, 2026-12-11 · 12/4 3,790.46·46.24 → 3,732.06·43.84달러, 12/10 금 −3.92%"},
        {"name": "연준 25bp 인상(4.00~4.25%)·달러지수 21개월 최고",
         "url": "https://www.sucdenfinancial.com/en/market-insights/metals-outlook/daily-base-metals-analysis/2026-12-11/",
         "note": "Sucden Financial, 2026-12-11 · 12/9 FOMC, 2027년 두 차례 추가 인상 시사, 달러지수 105.5"},
        {"name": "SCFI 3,715.63(+3.03%)·CCFI 1,917.29(+1.7%)",
         "url": "https://www.sse.net.cn/index/singleIndex?indexType=ccfi",
         "note": "상하이해운거래소, 2026-12-11 · 유럽 +4.1%, 한국 항로 −7.5%"},
        {"name": "BDI 3,247(−1.55%)·케이프 5,072(−4.30%)·수프라막스 1,950(+4.95%)",
         "url": "https://www.bairdmaritime.com/shipping/dry-cargo/bulkers/baltic-dry-bulk-index-extends-losses-to-over-one-week-low",
         "note": "Reuters/Baltic, 2026-12-11 · 케이프 5TC 46,003달러/일"},
        {"name": "CBOT 옥수수 444.00·소맥 560.25·대두 1,264.25센트",
         "url": "https://www.delongcompany.com/commentary/daily-closing-grain-update-12-11-26/",
         "note": "CME/DTN, 2026-12-11 · 옥수수 −3.5%·소맥 −4.1%·대두 +0.5%"},
        {"name": "FAO 11월 식량 132.0·곡물 113.6",
         "url": "https://www.fao.org/worldfoodsituation/foodpricesindex/en",
         "note": "FAO, 2026-12-04 · 식량 −1.3%, 곡물 −2.8%, 쌀 +4.8%"},
        {"name": "원·달러 1,319.60원 고시·서울 종가 1,327.70원",
         "url": "https://www.yna.co.kr/view/AKR20261211132100002",
         "note": "수출입은행 12/11 고시·서울외환시장 15:30 종가, 장중 1,335.30원"},
        {"name": "조달청 비축물자 판매가(12/11)",
         "url": "https://lmekorea.com/bbs/board.php?bo_table=contents_06_10&wr_id=1198",
         "note": "조달청, 2026-12-11 · 구리 1,792만·알루미늄 468만·납 301만 원(부가세 포함)"},
        {"name": "한국환경공단 재활용가능자원 가격조사(2026년 11월분)",
         "url": "https://www.recycling-info.or.kr/rrs/stat/envStatList.do?s_nttSj=KEC007",
         "note": "2026-11-10 조사 · PE 펠렛 983.9원, PP 펠렛 783.9원, 다음 공표 12/26→12/28"},
    ],
    "factCheck": {
        "title": "팩트체크 & 출처",
        "note": "값은 공개 고시·평가가와 거래소 통계로 확인했고 추정치를 넣지 않았습니다. 유가 등락은 같은 계약(브렌트 2월물·WTI 1월물)의 12/4와 12/11 정산가를 비교했습니다. 나프타는 CFR Japan(CommodityScope) 811.75→819.67달러를 썼고, 12/4 값이 그 주 저점이어서 이번 주는 상승입니다. 싱가포르 FOB는 87.48→85.82달러로 단위(배럴)가 달라 직접 비교할 수 없습니다. 중국 알루미늄 −7.96%는 SunSirs 현물(21,935→20,190위안)이고 SMM A00은 20,180위안으로 20위안 차이가 있습니다. LME 구리 −0.82%는 현물 결제가(12,007달러)이고 3개월물은 12,055.50달러로 낙폭이 더 작습니다. SHFE 구리 재고 40,060톤은 거래소 워런트·보관 가능 물량 합계이고, SMM이 집계하는 중국 사회재고(약 5만3,200톤)와는 다른 지표입니다. FAO 10월 값은 이번 발표에서 133.7로 수정돼 지난주 표의 133.9와 다릅니다. 원·달러는 수출입은행 12/11 고시 1,319.60원과 서울외환시장 15:30 종가 1,327.70원이 8원 넘게 차이 나며, 고시가 하루 전 시장을 반영합니다. 금은 MetalCharts 12/11 종가 3,732.06달러, 은 43.84달러를 기준으로 했고 같은 날 Kitco PM 스냅숏은 3,727.10·43.670달러입니다. 재생원료는 2026년 11월 공시값이고 다음 공표는 12/26이 토요일이라 12/28입니다.",
        "sources": [
            {"name": "브렌트 84.77·WTI 77.20달러, 주간 −7.49%·−7.16%", "note": "Dow Jones Market Data·Reuters, 2026-12-11"},
            {"name": "나프타 CFR Japan 819.67달러", "note": "CommodityScope, 2026-12-11"},
            {"name": "중국 알루미늄 20,190위안·SunSirs 49주", "note": "SunSirs·SMM, 2026-12-11"},
            {"name": "LME 구리 현물 12,007·SHFE 재고 40,060톤", "note": "Westmetall·SHFE, 2026-12-11"},
            {"name": "금 3,731.87·은 43.83달러", "note": "MetalCharts·Kitco, 2026-12-11"},
            {"name": "원·달러 고시 1,319.60원·종가 1,327.70원", "note": "수출입은행·서울외환시장, 2026-12-11"},
        ],
    },
    "disclaimer": "이 글은 공개 고시·평가가와 거래소 통계, 공개 보도만으로 작성했습니다. 같은 품목이라도 달러/위안, 현물/선물, VAT 포함 여부, 조사기관에 따라 값이 다르고, 중국 현물가는 위안/톤 국내 거래가로 한국 수입 견적가와 다릅니다. LME 현물과 3개월물, SHFE 거래소 재고와 중국 사회재고는 서로 다른 지표입니다. 재생원료는 월간 공시값이라 주간 신재 시세와 기준일이 다릅니다. 수입 계약의 실제 단가·관세·환율 적용은 품목 분류와 계약 조건에 따라 달라집니다.",
    "pdf": {
        "interpretation": [
            "<b>유가 −7.5%는 원료비 하락이 아니다.</b> 브렌트 2월물 91.63→84.77달러(−7.49%)인 주에 나프타 CFR Japan은 811.75→819.67달러(+0.98%)로 올랐습니다. 12월 크래커 원료 구매가 끝나 유가가 먼저 움직이고 원료는 1월 견적에서 따라옵니다.",
            "<b>중국이 미국보다 5배 크게 밀렸다.</b> LME 구리 현물 −0.82% vs 중국 현물 −4.04%, LME 알루미늄 −0.75% vs 중국 −7.96%입니다. 중국 알루미늄은 2025년 6월 10일 이후 최저로 8거래일 연속 하락했습니다.",
            "<b>구리 조임은 풀리는 중이다.</b> SHFE 재고 30,003→40,060톤(+33.5%), 워런트 2,020→11,280톤, 12월물−1월물 스프레드 5,000→4,300위안. 양산 프리미엄은 420달러로 11월 500달러 아래입니다.",
            "<b>귀금속은 연준이 눌렀다.</b> 12/9 25bp 인상과 2027년 두 차례 추가 인상 시사로 달러지수가 21개월 최고(105.5)가 되며 금 −1.65%·은 −5.21%입니다. 12/11 유가 급락으로 금은 하루 +1.31% 반등했습니다.",
            "<b>해운은 선종별로 갈렸다.</b> BDI −1.55%·케이프 −4.30%인데 수프라막스 +4.95%(2022-07-29 이후 최고), SCFI +3.03%로 유럽 +13.2%·지중해 +11.0%입니다.",
        ],
        "chain": [
            ("원유", "브렌트 84.77달러(−7.49%) · 두바이 79.10달러(−6.51%) · EIA 원유 재고 4억2,455만 배럴"),
            ("나프타", "CFR Japan 819.67달러(+0.98%) · 싱가포르 FOB 85.82(−1.90%) · 에틸렌 CFR 동북아 1,130달러"),
            ("기초유분", "벤젠 7,672.50위안(−0.31%) · PP 10,150위안 보합 · PDH·PP 가동률 이번 갱신 미확인"),
            ("중간재", "PC 13,550위안(−0.97%) · BPA 9,120위안(−1.08%) · EG 6,158.33위안(−5.86%)"),
            ("수출·운임", "SCFI 3,715.63(+3.03%) · BDI 3,247(−1.55%) · 원·달러 고시 1,319.60원"),
        ],
        "checkpoints": [
            "12/15 SHFE 구리 2612 최종거래일 — 백워데이션과 워런트 흐름이 1월 프리미엄을 결정.",
            "12/16~2027.1.12 조달청 비축물자 판매 중지 — 구리·알루미늄·납 재고를 중순 전에 확보.",
            "12/17 미국 11월 PCE — 1월 인상 확률 80% 반영. 달러지수와 금·은 방향.",
            "12/28 재생원자재 12월분 공시 — 신재 PE −3~4%가 재생 PE 펠렛에 반영되는지.",
        ],
    },
}

arts = json.load(open(os.path.join(ROOT, "data/articles.json"), encoding="utf-8"))
if any(a["id"] == AID for a in arts):
    print("already exists"); raise SystemExit(1)
arts.insert(0, entry)
json.dump(arts, open(os.path.join(ROOT, "data/articles.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("articles.json ok", len(arts))

# market.json — 나프타 기준 정합(CommodityScope) + 주간 요약 문구 보강
mkt = json.load(open(os.path.join(ROOT, "data/market.json"), encoding="utf-8"))
w = mkt["periods"]["weekly"]
for g in w["groups"]:
    for r in g["rows"]:
        if r.get("code") == "NAP-JP":
            r["prev"] = 811.75
            r["price"] = 819.67
            r["change"] = 7.92
            r["changePct"] = 0.98
            r["date"] = "2026-12-11"
            r["note"] = "CFR Japan 12/4 811.75달러 → 12/11 819.67달러(+1.0%). 유가 −7.5%와 반대 방향."
            r["sourceName"] = "CommodityScope CFR Japan 평가가"
            r["sourceUrl"] = "https://commodityscope.com/markets/naphtha-japan-cfr"
json.dump(mkt, open(os.path.join(ROOT, "data/market.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("market.json ok")

# ticker
site = json.load(open(os.path.join(ROOT, "data/site.json"), encoding="utf-8"))
ticker = [t for t in site.get("ticker", []) if t.get("articleId") != AID]
ticker.insert(0, {"text": "주간 원자재 — 브렌트 −7.5%인데 나프타 +1.0%, 중국 알루미늄은 18개월 최저",
                  "articleId": AID})
site["ticker"] = ticker[:4]
json.dump(site, open(os.path.join(ROOT, "data/site.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ticker ok", [t["articleId"] for t in site["ticker"]])

# Korean article page
a = next(x for x in arts if x["id"] == AID)
tpl = open(os.path.join(ROOT, "article.html"), encoding="utf-8").read()
page = build.prefix_relative_urls(tpl, "../")
page = build.HEAD_RE.sub(lambda m: build.article_head(site, a), page, count=1)
page = build.NOSCRIPT_RE.sub(lambda m: build.article_noscript(site, a), page, count=1)
locales = build.article_locales(a)
page = i18n_pages.retarget_shell(page, "ko", f"a/{AID}.html", locales=locales)
page = structured_data.inject(page, structured_data.article_ld(site, a, "ko"), structured_data.faq_ld(a, "ko"))
page = build.ARTICLE_PAGE_MARK + "\n" + page
open(os.path.join(ROOT, "a", AID + ".html"), "w", encoding="utf-8").write(page)
print("ko page ok")

print("archive:", build_archive_pages.build())
build.write_feed(site, arts)
build.write_sitemap(site, arts)
build.write_llms_txt(site, arts)
print("sitemap pages:", build_sitemap_page.build())
build.write_fallbacks(site, arts)
print("done")
