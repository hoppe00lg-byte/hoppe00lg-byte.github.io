#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""_add_trade_template_banner.py — 해상운임 계산기(freight)·무역서식(forms) 4개 언어판 하단에
'수입원가·관부가세·PI/CI/PL 통합 엑셀 템플릿' 안내 배너를 넣는다.

- 크몽 심사 중(#887749)이라 CTA는 프로필로 연결하고 data-gig="887749"만 남겨 둔다.
- 승인 후 아래 GIG_HREF 한 곳만 `/gig/887749`로 바꾸면 8개 파일이 한 번에 교체된다.

  python3 work/webzine-site/_add_trade_template_banner.py
"""
from __future__ import annotations

import os

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILE = "https://kmong.com/@%EC%84%9C%EC%A7%84%ED%95%9C"
GIG = "887749"
MARK = "<!-- IB:TRADE-TPL-BANNER -->"

COPY = {
    "ko": dict(
        aria="수입원가 통합 엑셀 템플릿 안내",
        kicker="EXCEL TEMPLATE · 수입원가 · 관부가세 · PI/CI/PL",
        title="이 계산을 엑셀 한 파일로 쓰고 싶다면",
        desc=("환율만 넣으면 개당 원가와 마진이 계산되고, 같은 숫자로 Proforma Invoice·Commercial Invoice·"
              "Packing List 영문 서류 3종까지 만들어지는 9시트 통합 템플릿입니다. 이 페이지의 계산 방식에 "
              "품목 5줄·인코텀즈 4조건·컨테이너 3종 비교를 더했습니다."),
        cta="엑셀 템플릿 보기",
        note="크몽 심사 중 · 승인되면 바로 연결됩니다 · 15,000원부터",
    ),
    "en": dict(
        aria="Import cost Excel template",
        kicker="EXCEL TEMPLATE · LANDED COST · PI/CI/PL",
        title="Want to run this calculation in one Excel file?",
        desc=("Enter the exchange rate and it calculates unit cost and margin, then carries the same numbers "
              "into a Proforma Invoice, Commercial Invoice and Packing List. Nine linked sheets, with five "
              "item rows, four Incoterms and three container sizes added to the method used on this page."),
        cta="See the Excel template",
        note="Under review on Kmong · the link goes live once approved · from KRW 15,000",
    ),
    "ja": dict(
        aria="輸入原価 統合エクセルテンプレートのご案内",
        kicker="EXCEL TEMPLATE · 輸入原価 · PI/CI/PL",
        title="この計算をエクセル1ファイルで回したいなら",
        desc=("為替レートを入れるだけで1個あたりの原価と粗利が計算され、同じ数字が Proforma Invoice・"
              "Commercial Invoice・Packing List の英語書類3種にそのまま入ります。9シート連動。"
              "このページの計算方式に、品目5行・インコタームズ4条件・コンテナ3サイズの比較を加えました。"),
        cta="エクセルテンプレートを見る",
        note="Kmongで審査中 · 承認後にリンクされます · 15,000ウォンから",
    ),
    "zh": dict(
        aria="进口成本 综合Excel模板说明",
        kicker="EXCEL TEMPLATE · 进口成本 · PI/CI/PL",
        title="想把这套计算放进一个 Excel 文件里？",
        desc=("填入汇率即可算出单个成本与毛利，同一组数字会自动进入 Proforma Invoice、Commercial Invoice、"
              "Packing List 三份英文单据。共9个工作表联动，并在本页算法上增加了5行品项、4种贸易术语、"
              "3种集装箱的比较。"),
        cta="查看 Excel 模板",
        note="Kmong 审核中 · 通过后即可点击 · 15,000 韩元起",
    ),
}

FILES = {
    "ko": ["freight.html", "forms.html"],
    "en": ["en/freight.html", "en/forms.html"],
    "ja": ["ja/freight.html", "ja/forms.html"],
    "zh": ["zh/freight.html", "zh/forms.html"],
}


def banner(c: dict, indent: str = "    ") -> str:
    return (
        f'{indent}<aside class="ib-promo ib-promo--b2b" aria-label="{c["aria"]}" data-tpl="import-cost-excel">\n'
        f'{indent}  <span class="ib-promo-kicker">{c["kicker"]}</span>\n'
        f'{indent}  <h3 class="ib-promo-title">{c["title"]}</h3>\n'
        f'{indent}  <p class="ib-promo-desc">{c["desc"]}</p>\n'
        f'{indent}  <span class="ib-promo-acts">'
        f'<a class="ib-promo-cta" href="{PROFILE}" data-gig="{GIG}" target="_blank" '
        f'rel="noopener noreferrer">{c["cta"]}</a></span>\n'
        f'{indent}  <span class="ib-promo-note">{c["note"]}</span>\n'
        f'{indent}</aside>\n'
    )


def main() -> int:
    for lang, rels in FILES.items():
        for rel in rels:
            path = os.path.join(HERE, rel)
            with open(path, encoding="utf-8") as f:
                html = f.read()
            if MARK in html:
                print(f"{rel}: 이미 있음 — 건너뜀")
                continue
            anchor = '    <section class="fr-legal"' if "freight" in rel else '    <section class="fm-legal"'
            if anchor not in html:
                anchor = '  <section class="fr-legal"' if "freight" in rel else '  <section class="fm-legal"'
            assert anchor in html, rel
            block = banner(COPY[lang]) + f"    {MARK}\n"
            html = html.replace(anchor, block + anchor, 1)
            with open(path, "w", encoding="utf-8") as f:
                f.write(html)
            print(f"{rel}: 배너 삽입 완료")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
