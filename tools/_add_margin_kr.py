#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""margin-kr.html 을 사이트 빌드·내비·사이트맵에 등록합니다(멱등).

  python3 tools/_add_margin_kr.py

등록하는 곳
  · tools/nav_spec.py      — '무역·조달·시황' 메뉴에 항목 + 현재 페이지 표시
  · tools/i18n_pages.py    — /en/ /zh/ /ja/ 페이지 생성 대상
  · tools/i18n_extract.py  — 화면 문자열 수집 대상
  · tools/i18n_verify.py   — 4개국어 렌더링 검증 대상
  · tools/build_sitemap_page.py — 사이트맵 페이지 도구 목록
  · tools/build.py         — 내비 필수 목록·sitemap.xml 우선순위

여러 번 실행해도 같은 결과가 됩니다.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def edit(rel, pairs, marker):
    path = os.path.join(ROOT, rel)
    with open(path, encoding="utf-8") as f:
        s = f.read()
    if marker in s:
        print(f"  = {rel} (이미 등록됨)")
        return False
    for old, new in pairs:
        if old not in s:
            raise SystemExit(f"{rel}: 앵커를 찾지 못했습니다 → {old[:60]!r}")
        s = s.replace(old, new, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print(f"  + {rel}")
    return True


NAV_ITEM = '''            {"key": "margin", "href": "margin-kr.html",
             "label": {"ko": "국내 마진·ROAS 손익분기", "en": "KR margin & break-even ROAS",
                       "zh": "韩国利润·保本 ROAS", "ja": "国内粗利・損益分岐ROAS"}},'''

SITEMAP_ITEM = '''            {"href": "margin-kr.html", "tool": True,
             "title": {"ko": "국내 쇼핑몰 마진·ROAS 손익분기 계산기", "en": "KR marketplace margin & break-even ROAS calculator",
                       "zh": "韩国电商平台利润·保本 ROAS 计算器", "ja": "国内モール粗利・損益分岐ROAS計算機"},
             "desc": {"ko": "판매가·원가·수수료·반품·부가세·광고비를 넣으면 개당 순이익, 손익분기 ROAS, 목표 마진 판매가를 계산하고 스마트스토어·쿠팡·11번가·지마켓을 같은 조건으로 비교합니다.",
                      "en": "Price, cost, commission, returns, VAT and ad spend in; profit per unit, break-even ROAS and the price for a target margin out, with Smart Store, Coupang, 11st and Gmarket compared on the same terms.",
                      "zh": "输入售价、成本、佣金、退货率、增值税与广告费，得出单件净利润、保本 ROAS 与目标利润率对应的售价，并在同一条件下比较智能商店、Coupang、11st 与 Gmarket。",
                      "ja": "販売価格・原価・手数料・返品率・付加価値税・広告費を入れると、1個あたり純利益・損益分岐ROAS・目標粗利を満たす販売価格を計算し、スマートストア・Coupang・11st・Gmarketを同一条件で比較します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
'''


def main():
    changed = 0
    changed += edit("tools/nav_spec.py", [
        ('''            {"key": "seller", "href": "seller.html",
             "label": {"ko": "셀러·마케터 툴", "en": "Seller & marketer tools",
                       "zh": "卖家·营销工具", "ja": "セラー・マーケター向けツール"}},''',
         '''            {"key": "seller", "href": "seller.html",
             "label": {"ko": "셀러·마케터 툴", "en": "Seller & marketer tools",
                       "zh": "卖家·营销工具", "ja": "セラー・マーケター向けツール"}},
''' + NAV_ITEM),
        ('    "seller.html": ("trade", "seller"),',
         '    "seller.html": ("trade", "seller"),\n    "margin-kr.html": ("trade", "margin"),'),
    ], marker='"margin-kr.html": ("trade", "margin")')

    changed += edit("tools/i18n_pages.py", [
        ('"creator.html", "adsense.html",', '"creator.html", "adsense.html", "margin-kr.html",'),
    ], marker='"margin-kr.html", "salary.html"')

    changed += edit("tools/i18n_extract.py", [
        ('    ("review-reply.html", "#rv-cards .rv-card", 1.4),',
         '    ("review-reply.html", "#rv-cards .rv-card", 1.4),\n    ("margin-kr.html", "#mg-net", 1.2),'),
    ], marker='"margin-kr.html", "#mg-net", 1.2')

    changed += edit("tools/i18n_verify.py", [
        ('    ("resell.html", "#rs-out .rs-card", "resell"),',
         '    ("resell.html", "#rs-out .rs-card", "resell"),\n    ("margin-kr.html", "#mg-net", "margin-kr"),'),
    ], marker='"margin-kr.html", "#mg-net", "margin-kr"')

    changed += edit("tools/build_sitemap_page.py", [
        ('            {"href": "adsense.html", "tool": True,', SITEMAP_ITEM + '            {"href": "adsense.html", "tool": True,'),
    ], marker='{"href": "margin-kr.html", "tool": True')

    changed += edit("tools/build.py", [
        ('"saju.html", "lotto.html", "music.html", "creator.html", "adsense.html", "style.html", "links.html")',
         '"saju.html", "lotto.html", "music.html", "creator.html", "adsense.html", "margin-kr.html", "style.html", "links.html")'),
        ('        ("adsense.html", "0.8"),',
         '        ("adsense.html", "0.8"),\n        ("margin-kr.html", "0.8"),'),
    ], marker='"margin-kr.html", "0.8"')

    print(f"등록 완료: {changed}개 파일 변경")
    return 0


if __name__ == "__main__":
    sys.exit(main())
