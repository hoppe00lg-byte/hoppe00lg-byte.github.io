#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""add_resell_promo.py — resell.html 4개 언어판에 "내 품목으로 다시 돌리기" 안내 배너를 넣는다.

  상단: 히어로 바로 아래 (무료 체험 → 내 목록으로 확장)
  하단: FAQ 뒤 (계산을 마친 사람에게 한 번 더)

  2026-11-29: 외부 판매 페이지 연결을 걷어내고 무료 도구·텔레그램 안내로 바꿨습니다.

  python3 work/webzine-site/_add_resell_promo.py
"""
from __future__ import annotations

import os

HERE = os.path.dirname(os.path.abspath(__file__))
TELEGRAM = "https://t.me/insightbrief_kr"

TOP = {
    "ko": dict(
        aria="취급 품목으로 다시 돌리는 방법",
        kicker="SCANNER · NOTHING TO INSTALL",
        title="이 화면을 내 취급 품목으로 돌리고 싶다면",
        desc=("여기 공개한 상품 54종·명품 50종·기념카드는 맛보기입니다. 내가 파는 품목의 매입가와 "
              "수수료를 표로 정리해 두고, 시세가 움직일 때 이 계산기에 다시 넣으면 같은 방식으로 "
              "순수익을 확인할 수 있습니다."),
        cta="오늘 스캔 결과 먼저 보기",
        ghost="새 리포트 텔레그램",
        note="무료 · 회원가입 없음 · 입력값 서버 전송 없음",
    ),
    "en": dict(
        aria="Running this page on your own product list",
        kicker="SCANNER · NOTHING TO INSTALL",
        title="Want to run this on your own product list?",
        desc=("The 54 goods, 50 luxury items and collectible cards published here are a sample. Keep your "
              "own list of buy prices and fees in a table, then put the numbers back into this calculator "
              "whenever prices move to check net profit the same way."),
        cta="See today's scan first",
        ghost="New reports on Telegram",
        note="Free · no sign-up · nothing sent to a server",
    ),
    "zh": dict(
        aria="用自己的品项再跑一遍的方法",
        kicker="SCANNER · NOTHING TO INSTALL",
        title="想把这一页用在自己的品项上吗？",
        desc=("这里公开的 54 种商品、50 种奢侈品与集换式卡牌只是样例。把自己在卖品项的进货价与"
              "手续费整理成表，行情变动时再输入这个计算器，就能用同样方式确认净利润。"),
        cta="先看今天的扫描结果",
        ghost="Telegram 新报告",
        note="免费 · 无需注册 · 输入值不上传服务器",
    ),
    "ja": dict(
        aria="自分の品目で回す方法",
        kicker="SCANNER · NOTHING TO INSTALL",
        title="この画面を自分の取扱品目で回したいなら",
        desc=("ここで公開している商品54種・高級品50種・トレカはサンプルです。自分が売る品目の仕入れ値と"
              "手数料を表にまとめておき、相場が動いたときにこの計算機へ入れ直せば同じやり方で"
              "純利益を確認できます。"),
        cta="今日のスキャン結果を先に見る",
        ghost="新しいレポートをTelegramで",
        note="無料・登録不要・入力値はサーバーに送信されません",
    ),
}

BOTTOM = {
    "ko": dict(
        aria="품목이 많을 때의 확인 순서",
        kicker="FROM DEMO TO MY LIST",
        title="여기서 계산한 품목이 100개를 넘는다면",
        desc=("같은 계산을 손으로 반복하지 않도록, 취급 품목을 표로 정리해 두고 수수료·배송비·환율이 "
              "바뀔 때마다 이 계산기에 다시 넣는 순서를 권합니다. 새 리포트는 텔레그램에서 받아 보세요."),
        cta="텔레그램에서 받기",
        ghost="",
        note="무료 도구 · 언제든 해지",
    ),
    "en": dict(
        aria="How to check a long product list",
        kicker="FROM DEMO TO MY LIST",
        title="If the list you calculate here passes 100 items",
        desc=("Rather than repeating the same sums by hand, keep your items in a table and re-run this "
              "calculator whenever fees, shipping or exchange rates change. New reports come on Telegram."),
        cta="Get them on Telegram",
        ghost="",
        note="Free tool · unsubscribe any time",
    ),
    "zh": dict(
        aria="品项很多时的核对顺序",
        kicker="FROM DEMO TO MY LIST",
        title="如果在这里计算的品项超过 100 个",
        desc=("为了不手工重复同样的计算，建议把品项整理成表，在手续费、运费或汇率变动时重新输入这个"
              "计算器。新报告可在 Telegram 接收。"),
        cta="在 Telegram 接收",
        ghost="",
        note="免费工具 · 可随时退订",
    ),
    "ja": dict(
        aria="品目が多いときの確認手順",
        kicker="FROM DEMO TO MY LIST",
        title="ここで計算する品目が100を超えるなら",
        desc=("同じ計算を手で繰り返さないよう、取扱品目を表にまとめておき、手数料・送料・為替が動く"
              "たびにこの計算機へ入れ直すのがおすすめです。新しいレポートはTelegramで受け取れます。"),
        cta="Telegramで受け取る",
        ghost="",
        note="無料ツール・いつでも解除",
    ),
}


def promo(c: dict, cls: str = "ib-promo ib-promo--b2b", indent: str = "    ") -> str:
    acts = f'<a class="ib-promo-cta" href="{TELEGRAM}" target="_blank" rel="noopener noreferrer">{c["cta"]}</a>'
    if c.get("ghost"):
        acts += (f'<a class="ib-promo-cta ib-promo-cta--ghost" href="{TELEGRAM}" target="_blank" '
                 f'rel="noopener noreferrer">{c["ghost"]}</a>')
    return (
        f'{indent}<aside class="{cls}" aria-label="{c["aria"]}">\n'
        f'{indent}  <span class="ib-promo-kicker">{c["kicker"]}</span>\n'
        f'{indent}  <h3 class="ib-promo-title">{c["title"]}</h3>\n'
        f'{indent}  <p class="ib-promo-desc">{c["desc"]}</p>\n'
        f'{indent}  <span class="ib-promo-acts">{acts}</span>\n'
        f'{indent}  <span class="ib-promo-note">{c["note"]}</span>\n'
        f'{indent}</aside>\n'
    )


FILES = {"ko": "resell.html", "en": "en/resell.html", "zh": "zh/resell.html", "ja": "ja/resell.html"}
MARK_T = "<!-- IB:RESELL-PROMO-TOP -->"
MARK_B = "<!-- IB:RESELL-PROMO-BOTTOM -->"


def main() -> int:
    for lang, rel in FILES.items():
        path = os.path.join(HERE, rel)
        with open(path, encoding="utf-8") as f:
            html = f.read()
        if MARK_T in html:
            print(f"{rel}: 이미 있음 — 건너뜀")
            continue
        # 상단: 히어로 아래
        anchor_top = "    <!-- IB:RESELL-PICKS "
        assert anchor_top in html, rel
        html = html.replace(anchor_top, promo(TOP[lang]) + f"\n    {MARK_T}\n" + anchor_top, 1)
        # 하단: FAQ 뒤
        anchor_bot = '    <p class="rs-xlink">'
        assert anchor_bot in html, rel
        html = html.replace(anchor_bot, promo(BOTTOM[lang]) + f"\n    {MARK_B}\n" + anchor_bot, 1)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"{rel}: 배너 2개 삽입 완료")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
