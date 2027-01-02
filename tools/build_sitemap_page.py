#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""사이트맵 페이지를 만듭니다: sitemap.html · /en/sitemap.html · /zh/sitemap.html · /ja/sitemap.html

  python3 tools/build_sitemap_page.py            # 4개국어 모두
  python3 tools/build_sitemap_page.py --lang en  # 한 언어만

· 페이지 내용(지면 목록·설명)은 이 파일의 SECTIONS 하나에 모여 있고,
  한국어·영어·중국어·일본어 문구를 각각 적어 둡니다(기계번역을 쓰지 않습니다).
· 상단 내비는 tools/nav_spec.py 정의를 그대로 씁니다.
· 최신 기사 목록은 data/articles*.json 에서 그때그때 12편을 읽어 채웁니다.
· tools/build.py 가 기사 발행 뒤 자동으로 부르므로, 새 기사가 올라가면
  4개국어 사이트맵의 최신 기사 목록도 함께 갱신됩니다.
"""
import argparse
import datetime
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nav_spec
import apply_nav
from i18n_core import article_locales

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DATA = os.path.join(ROOT, "data")
BASE = "https://insightbriefnews.com"
PAGE = "sitemap.html"
NAV_CSS_VER = apply_nav.NAV_CSS_VER
NAV_JS_VER = apply_nav.NAV_JS_VER
I18N_VER = "20261124a"
CSS_VER = "20261125a"

LANGS = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en", "zh": "zh", "ja": "ja"}
HTML_LANG = {"ko": "ko", "en": "en", "zh": "zh-Hans", "ja": "ja"}
OG_LOCALE = {"ko": "ko_KR", "en": "en_US", "zh": "zh_CN", "ja": "ja_JP"}
SWITCH = {"ko": "KO", "en": "EN", "zh": "ZH", "ja": "JA"}
SWITCH_LANG = {"ko": "ko", "en": "en", "zh": "zh-Hans", "ja": "ja"}

LATEST_COUNT = 12


def e(value):
    return html.escape(str(value), quote=True)


# --- 페이지 문구 ------------------------------------------------------------
TEXT = {
    "ko": {
        "title": "사이트맵 — 전체 지면·무료 도구 한눈에 | INSIGHT BRIEF",
        "desc": "인사이트 브리프의 모든 지면과 무료 도구를 한 장에. 뉴스·리포트 5개 섹션, 조달청·기업검증 포털, 무역 이메일, 출장 허브, 마진·원가 계산기, 전시회 캘린더, 세무·법률 도구, 크리에이터·라이프 도구, 최신 기사 목록.",
        "kicker": "SITEMAP · 전체 지면 안내",
        "h1": "사이트맵",
        "lead": "인사이트 브리프의 모든 지면과 무료 도구를 한 장에 모았습니다. 메뉴 안쪽에 있던 조달청·기업검증 포털, 무역 이메일, 출장 허브, 마진·원가 계산기까지 여기서 바로 찾아갈 수 있습니다.",
        "jump": "바로 가기",
        "title_note": "기사·도구 주소까지 그대로 적었습니다. 즐겨찾기나 공유에 쓰세요.",
        "latest_h2": "최신 발행 기사",
        "latest_desc": "가장 최근에 발행한 12편입니다. 분류별로 보려면 위의 뉴스·리포트 섹션을 쓰세요.",
        "latest_more": "전체 기사 보기",
        "xml_note": "검색엔진과 리더기를 위한 전체 주소 목록은 <a href=\"sitemap.xml\">XML 사이트맵(sitemap.xml)</a> 과 <a href=\"feed.xml\">RSS 피드</a> 에 있습니다. 이 페이지의 지면 목록은 기사 발행 때마다 자동으로 갱신됩니다.",
        "lang_h2": "다른 언어로 보기",
        "lang_desc": "같은 지면을 영어·중국어·일본어로도 열 수 있습니다.",
        "skip": "본문 바로가기",
        "home": "홈으로",
        "tip": "제보하기",
        "homeAria": "INSIGHT BRIEF 홈으로",
        "search": "키워드로 검색",
        "searchAria": "기사 검색",
        "searchOpen": "검색 열기",
        "brandKo": "인사이트 브리프",
        "tagline": "독립 경제·탐사 리서치 웹진",
        "slogan": "숫자 뒤의 맥락을 읽습니다",
    },
    "en": {
        "title": "Sitemap — every page and free tool | INSIGHT BRIEF",
        "desc": "Every page and free tool of INSIGHT BRIEF in one place: five news desks, the procurement and company-check portal, trade email writer, business trip hub, margin and cost calculators, exhibition calendar, tax and law tools, creator and life tools, and the latest stories.",
        "kicker": "SITEMAP · ALL PAGES",
        "h1": "Sitemap",
        "lead": "Every desk and every free tool of INSIGHT BRIEF on one page — including the ones that used to sit deep inside a menu: the procurement and company-check portal, the trade email writer, the business trip hub and the margin and cost calculators.",
        "jump": "Jump to",
        "title_note": "Paths are written out exactly as they are. Use them for bookmarks or sharing.",
        "latest_h2": "Latest stories",
        "latest_desc": "The twelve most recent reports. For a single desk, use the news section above.",
        "latest_more": "Browse all stories",
        "xml_note": "The full list of addresses for search engines and readers is in the <a href=\"sitemap.xml\">XML sitemap</a> and the <a href=\"feed.xml\">RSS feed</a>. This page refreshes its lists every time a story is published.",
        "lang_h2": "Other languages",
        "lang_desc": "The same pages are available in Korean, Chinese and Japanese.",
        "skip": "Skip to content",
        "home": "Home",
        "tip": "Send a tip",
        "homeAria": "INSIGHT BRIEF home",
        "search": "Search stories",
        "searchAria": "Search stories",
        "searchOpen": "Open search",
        "brandKo": "Insight Brief",
        "tagline": "Independent economics & investigative research magazine",
        "slogan": "We read the context behind the numbers",
    },
    "zh": {
        "title": "网站地图 — 全部页面与免费工具 | INSIGHT BRIEF",
        "desc": "把 INSIGHT BRIEF 的全部页面与免费工具集中在一页：五个新闻版面、采购厅·企业验证门户、贸易邮件撰写、出差中心、利润·成本计算器、展会日历、税务与法律工具、创作者与生活工具，以及最新报道。",
        "kicker": "SITEMAP · 全部页面",
        "h1": "网站地图",
        "lead": "把 INSIGHT BRIEF 的所有版面和免费工具集中在一页。以前藏在菜单深处的采购厅·企业验证门户、贸易邮件、出差中心、利润·成本计算器，也能从这里直接打开。",
        "jump": "快捷跳转",
        "title_note": "页面把地址原样写出，可直接用于收藏或分享。",
        "latest_h2": "最新报道",
        "latest_desc": "最近发布的 12 篇报道。按分类查看请使用上方的新闻·报告版面。",
        "latest_more": "查看全部报道",
        "xml_note": "面向搜索引擎与阅读器的完整地址列表在 <a href=\"sitemap.xml\">XML 网站地图</a> 与 <a href=\"feed.xml\">RSS 订阅</a> 中。本页面的版面列表会在每次发稿后自动更新。",
        "lang_h2": "其他语言",
        "lang_desc": "同样的版面也可以用韩语、英语、日语打开。",
        "skip": "跳到正文",
        "home": "首页",
        "tip": "提供线索",
        "homeAria": "INSIGHT BRIEF 首页",
        "search": "搜索关键词",
        "searchAria": "搜索报道",
        "searchOpen": "打开搜索",
        "brandKo": "洞察简报",
        "tagline": "独立经济·调查报告媒体",
        "slogan": "读懂数字背后的脉络",
    },
    "ja": {
        "title": "サイトマップ — 全ページと無料ツール | INSIGHT BRIEF",
        "desc": "INSIGHT BRIEF の全ページと無料ツールを1ページに。5つのニュース面、調達庁・企業審査ポータル、貿易メール作成、出張ハブ、粗利・原価計算、展示会カレンダー、税務・法律ツール、クリエイター・生活ツール、最新記事まで。",
        "kicker": "SITEMAP · 全ページ案内",
        "h1": "サイトマップ",
        "lead": "INSIGHT BRIEF のすべての紙面と無料ツールを1ページにまとめました。これまでメニューの奥にあった調達庁・企業審査ポータル、貿易メール、出張ハブ、粗利・原価計算もここから直接開けます。",
        "jump": "ジャンプ",
        "title_note": "アドレスはそのまま記載しています。ブックマークや共有にどうぞ。",
        "latest_h2": "最新の記事",
        "latest_desc": "直近に公開した12本です。分野別に見るには上のニュース面をご利用ください。",
        "latest_more": "すべての記事を見る",
        "xml_note": "検索エンジンとリーダー向けの全アドレス一覧は <a href=\"sitemap.xml\">XML サイトマップ</a> と <a href=\"feed.xml\">RSS フィード</a> にあります。このページの一覧は記事の公開ごとに自動で更新されます。",
        "lang_h2": "他の言語",
        "lang_desc": "同じ紙面を韓国語・英語・中国語でも開けます。",
        "skip": "本文へ",
        "home": "ホーム",
        "tip": "情報提供",
        "homeAria": "INSIGHT BRIEF ホーム",
        "search": "キーワードで検索",
        "searchAria": "記事を検索",
        "searchOpen": "検索を開く",
        "brandKo": "インサイト・ブリーフ",
        "tagline": "独立系・経済調査メディア",
        "slogan": "数字の裏側の文脈を読む",
    },
}


# --- 지면 목록 --------------------------------------------------------------
# href 는 언어 폴더 안에서의 상대 경로(모든 언어 페이지가 같은 모양).
# tool=True 는 계산기·생성기 같은 '바로 쓰는 도구'로 표시합니다.
SECTIONS = [
    {
        "id": "news",
        "no": "01",
        "title": {"ko": "뉴스·리포트", "en": "News & reports",
                  "zh": "新闻·报告", "ja": "ニュース・レポート"},
        "desc": {"ko": "경제·금융, 무역·원자재, AI·테크, 재난·안전 현장을 데이터와 인터뷰로 추적합니다.",
                 "en": "Economy, trade and commodities, AI and tech, and disaster and safety — tracked with data and interviews.",
                 "zh": "以数据和访谈追踪经济·金融、贸易·原材料、AI·科技、灾难·安全现场。",
                 "ja": "経済・金融、貿易・原材料、AI・テック、災害・安全の現場をデータとインタビューで追います。"},
        "items": [
            {"href": "a/",
             "title": {"ko": "전체 기사", "en": "All stories", "zh": "全部报道", "ja": "すべての記事"},
             "desc": {"ko": "발행한 모든 리포트를 최신순으로 봅니다.",
                      "en": "Every report we have published, newest first.",
                      "zh": "按最新顺序查看已发布的全部报道。",
                      "ja": "公開した全レポートを新しい順に。"},
             "tag": {"ko": "전체", "en": "All", "zh": "全部", "ja": "すべて"}},
            {"href": "./?cat=ai",
             "title": {"ko": "AI·테크", "en": "AI & Tech", "zh": "AI·科技", "ja": "AI・テック"},
             "desc": {"ko": "기술이 바꾸는 일의 방식 — 모델·반도체·자동화 현장.",
                      "en": "How technology changes the way work is done: models, chips, automation.",
                      "zh": "技术如何改变工作方式：模型、芯片、自动化现场。",
                      "ja": "技術が仕事のやり方をどう変えるか。モデル・半導体・自動化の現場。"},
             "tag": {"ko": "분류", "en": "Desk", "zh": "分类", "ja": "分野"}},
            {"href": "./?cat=economy",
             "title": {"ko": "경제·금융", "en": "Economy & Finance", "zh": "经济·金融", "ja": "経済・金融"},
             "desc": {"ko": "금리·물가·가계의 숫자를 데이터로 읽습니다.",
                      "en": "Rates, prices and household numbers, read through data.",
                      "zh": "用数据读懂利率、物价与家庭收支。",
                      "ja": "金利・物価・家計の数字をデータで読みます。"},
             "tag": {"ko": "분류", "en": "Desk", "zh": "分类", "ja": "分野"}},
            {"href": "./?cat=trade",
             "title": {"ko": "무역·원자재", "en": "Trade & Commodities", "zh": "贸易·原材料", "ja": "貿易・原材料"},
             "desc": {"ko": "원료와 공급망의 흐름, 수출입 판가를 다룹니다.",
                      "en": "Raw materials, supply chains and export pricing.",
                      "zh": "原材料与供应链的走向、进出口价格。",
                      "ja": "原材料とサプライチェーンの流れ、輸出入価格。"},
             "tag": {"ko": "분류", "en": "Desk", "zh": "分类", "ja": "分野"}},
            {"href": "./?cat=fire",
             "title": {"ko": "재난·안전", "en": "Disaster & Safety", "zh": "灾难·安全", "ja": "災害・安全"},
             "desc": {"ko": "소방 현장에서 보는 재난 예방과 대응.",
                      "en": "Disaster prevention and response seen from the fire ground.",
                      "zh": "从消防现场看灾难预防与应对。",
                      "ja": "消防現場から見る災害予防と対応。"},
             "tag": {"ko": "분류", "en": "Desk", "zh": "分类", "ja": "分野"}},
            {"href": "./?cat=investigative",
             "title": {"ko": "주간 탐사보도", "en": "Weekly investigations", "zh": "每周调查报道", "ja": "週刊調査報道"},
             "desc": {"ko": "기록과 인터뷰로 확인한 탐사보도를 모았습니다.",
                      "en": "Investigations confirmed by records and interviews, collected each week.",
                      "zh": "以记录和访谈确认的调查报道合集。",
                      "ja": "記録とインタビューで確認した調査報道をまとめました。"},
             "tag": {"ko": "주간", "en": "Weekly", "zh": "每周", "ja": "週刊"}},
        ],
    },
    {
        "id": "invest",
        "no": "02",
        "title": {"ko": "투자·부동산", "en": "Invest & real estate",
                  "zh": "投资·房产", "ja": "投資・不動産"},
        "desc": {"ko": "집을 사고 토지를 고르는 판단과 주식·채권 투자 계산을 숫자로. 부동산 매수·대출·주거비, 토지 사기 방어 진단과 함께 수익률·평단가·배당·채권 YTM·듀레이션·자산배분 7가지 계산기를 모읍니다.",
                 "en": "Buying a home, choosing land and investing in stocks and bonds, decided with numbers — property purchase, mortgage, housing cost and land-scam checks plus seven calculators for returns, average cost, dividends, bond YTM, duration and allocation.",
                 "zh": "用数字判断买房、选地与股票债券投资——购房·贷款·居住成本、土地诈骗防御诊断，以及收益、均价、股息、债券 YTM、久期与资产配置七种计算器。",
                 "ja": "家を買い、土地を選び、株式・債券に投資する判断を数字で。購入・融資・住居費、土地詐欺の防御に加え、リターン・平均単価・配当・債券YTM・デュレーション・資産配分の7つの計算機をまとめます。"},
        "items": [
            {"href": "realestate.html", "tool": True,
             "title": {"ko": "부동산·토지 인사이트 (전세가율·적정단가·맹지 판독)", "en": "Real estate & land insight (deposit ratio, fair price, landlocked check)",
                       "zh": "房地产·土地洞察（全租比率·合理单价·袋地判读）", "ja": "不動産・土地インサイト（チョンセ比率・適正単価・袋地判定）"},
             "desc": {"ko": "매매가·전세가·소득으로 전세가율·갭투자 필요자금·스트레스 DSR 대출 한도·취득세·총주거비·수익률·입지 점수를 계산하고, 토지는 공시지가·실거래·경매 3종을 비교해 보수적·적정·상한 매수단가와 맹지·지분 쪼개기·기획부동산 위험도를 판정합니다. 결과는 A4 PDF 리포트로.",
                      "en": "From price, jeonse deposit and income: deposit ratio, gap cash, stress-DSR loan limit, acquisition tax, housing cost, yield and a location score. For land, three price references produce a conservative, fair and maximum price, with landlocked, split-share and speculative-sale risk screened. Save it as an A4 PDF report.",
                      "zh": "用房价·全租价·收入算出全租比率、缺口资金、压力 DSR 贷款额度、取得税、总居住成本、收益率与区位得分；土地则比较公示地价·实际交易·拍卖三种价格，给出保守·合理·上限买入单价，并判定袋地、份额拆分与投机性土地分售风险。结果可存为 A4 PDF 报告。",
                      "ja": "売買価格・チョンセ価格・所得からチョンセ比率・ギャップ資金・ストレスDSR借入上限・取得税・総住居費・利回り・立地スコアを計算し、土地は公示地価・実勢・競売の3価格を比べて保守的・適正・上限の購入単価と袋地・持分分割・悪質分譲リスクを判定します。結果はA4 PDFレポートに。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "investment.html", "tool": True,
             "title": {"ko": "주식·채권 투자 분석 센터 (통합 허브·7가지 계산기)", "en": "Stock & bond investment lab (hub and seven calculators)",
                       "zh": "股票·债券投资分析中心（总览与七种计算器）", "ja": "株式・債券 投資分析センター（ハブと7つの計算機）"},
             "desc": {"ko": "수익률·손익분기점, 평단가(물타기), 목표주가, 배당 재투자, 채권 YTM, 채권 가격·듀레이션, 주식·채권·현금 자산배분까지 7가지 계산기를 한 곳에. 대표 프리셋과 직접 입력, 세율·수수료 수정, A4 PDF 리포트.",
                      "en": "Seven calculators in one place: return and break-even, average cost, target price, dividend reinvestment, bond YTM, bond price and duration, and stock/bond/cash allocation — with presets, editable rates and an A4 PDF report.",
                      "zh": "收益率·保本点、均价（补仓）、目标价、股息再投资、债券 YTM、债券价格·久期、股票·债券·现金资产配置七种计算器集中一处，含预设、可改税率与 A4 PDF 报告。",
                      "ja": "リターン・損益分岐、平均単価（買い増し）、目標株価、配当再投資、債券YTM、債券価格・デュレーション、株式・債券・現金の資産配分の7つを一箇所に。プリセット、税率変更、A4 PDFレポート。"},
             "tag": {"ko": "허브", "en": "Hub", "zh": "总览", "ja": "ハブ"}},
            {"href": "stock-profit.html", "tool": True,
             "title": {"ko": "주식 수익률·손익분기점 계산기", "en": "Stock return & break-even calculator",
                       "zh": "股票收益率·保本点计算器", "ja": "株式リターン・損益分岐計算"},
             "desc": {"ko": "매수가·매도가·수량에 수수료와 세금(코스피 0.20%, 코스닥 0.20%, 비상장 0.35%, 해외 양도세 22%·250만원 공제)을 넣어 평가손익·세후 수익률·손익분기 매도가·목표 수익률별 매도가를 계산합니다.",
                      "en": "Buy price, sell price and quantity with fees and taxes (KOSPI 0.20%, KOSDAQ 0.20%, unlisted 0.35%, overseas 22% after a 2.5m won deduction) produce profit and loss, after-tax return, break-even and target-return prices.",
                      "zh": "把买卖价、数量与手续费、税金（主板 0.20%、创业板 0.20%、非上市 0.35%、海外 22% 与 250 万韩元扣除）计入，得出评估损益、税后收益率、保本价与各目标收益率所需价格。",
                      "ja": "売買価格・数量に手数料と税金（KOSPI 0.20%、KOSDAQ 0.20%、非上場0.35%、海外は22%・250万ウォン控除）を入れて、評価損益・税引後リターン・損益分岐・目標別の必要価格を計算します。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "stock-avg.html", "tool": True,
             "title": {"ko": "주식 평단가(물타기) 계산기", "en": "Average cost & averaging-down calculator",
                       "zh": "股票均价（补仓）计算器", "ja": "平均取得単価（買い増し）計算"},
             "desc": {"ko": "기존 평균단가·보유 수량과 추가 매수 최대 6건으로 새 평단가·총 투자금·회복 필요 상승률을 계산하고, 단가·수량 슬라이더와 목표 평단가 필요 수량까지 한 화면에.",
                      "en": "Up to six extra buys on top of your holding: new average, total invested, the rise needed to recover, price and quantity sliders and the quantity a target average requires.",
                      "zh": "以现有均价、持股与最多 6 笔加仓计算新均价、总投入、回本涨幅，并含单价/数量滑块与达到目标均价所需数量。",
                      "ja": "現在の平均単価・保有数量に最大6件の追加買付。新平均単価・投下資金・回復に必要な上昇率、単価・数量スライダー、目標平均に必要な数量まで。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "stock-target.html", "tool": True,
             "title": {"ko": "목표주가·목표수익률 계산기", "en": "Target price & target return calculator",
                       "zh": "目标价·目标收益率计算器", "ja": "目標株価・目標リターン計算"},
             "desc": {"ko": "목표 수익률이나 목표 금액에서 수수료·거래세·양도세를 역산해 필요 매도가와 현재가 대비 남은 상승률, 세후 예상손익을 계산합니다.",
                      "en": "From a target return or amount, back out fees, transaction tax and capital-gains tax to the price you need, the upside left and the after-tax profit.",
                      "zh": "从目标收益率或金额反推手续费、交易税与利得税，得出所需卖出价、剩余涨幅与税后预期损益。",
                      "ja": "目標リターンや目標金額から手数料・取引税・譲渡税を逆算し、必要売却価格・残り上昇率・税引後損益を計算します。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "stock-dividend.html", "tool": True,
             "title": {"ko": "배당금·배당 재투자 복리 계산기", "en": "Dividend & reinvestment compound calculator",
                       "zh": "股息·再投资复利计算器", "ja": "配当・再投資の複利計算"},
             "desc": {"ko": "세전·세후 연 배당과 월 평균, 배당 성장과 재투자를 반영한 N년 배당·누적 배당·자산 추이, 금융소득 2,000만원 종합과세 기준까지 한 화면에.",
                      "en": "Gross and after-tax annual and monthly dividends, the N-year dividend and asset path with growth and reinvestment, and the 20 million won financial-income threshold.",
                      "zh": "税前/税后年度与月度股息、含增长与再投资的 N 年股息与资产路径，以及 2,000 万韩元金融收入门槛。",
                      "ja": "税引前後の年間・月平均配当、成長と再投資を反映したN年後の配当と資産推移、金融所得2,000万ウォン基準まで。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "bond-ytm.html", "tool": True,
             "title": {"ko": "채권 만기수익률(YTM)·세후 이자 계산기", "en": "Bond YTM & after-tax interest calculator",
                       "zh": "债券到期收益率（YTM）·税后利息计算器", "ja": "債券利回り（YTM）・税引後利息計算"},
             "desc": {"ko": "현금흐름을 할인해 YTM을 수치해법(IRR)으로 풀고, 세전·세후 YTM, 연간 이자, 만기 상환액, 총 수익과 현금흐름표를 계산합니다.",
                      "en": "Cash flows are discounted to solve the YTM numerically (IRR): pre-tax and after-tax YTM, annual interest, redemption, total return and a cash-flow table.",
                      "zh": "对现金流量折现并以数值法（IRR）求 YTM，给出税前/税后 YTM、年度利息、到期偿还额、总收益与现金流量表。",
                      "ja": "キャッシュフローを割り引いてYTMを数値解法（IRR）で求め、税引前後のYTM、年間利息、償還額、総収益とキャッシュフロー表を出します。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "bond-price.html", "tool": True,
             "title": {"ko": "채권 가격·금리 변동·듀레이션 시뮬레이터", "en": "Bond price, rate shock & duration simulator",
                       "zh": "债券价格·利率变动·久期模拟", "ja": "債券価格・金利変動・デュレーション"},
             "desc": {"ko": "시장수익률로 이론가격과 맥컬리·수정 듀레이션, DV01, 볼록성을 계산하고 금리 ±0.25~±2.0%p 충격의 가격 변화를 표와 곡선으로 보여 줍니다.",
                      "en": "Theoretical price, Macaulay and modified duration, DV01 and convexity, with the price change for ±0.25 to ±2.0 point rate shocks in a table and curve.",
                      "zh": "以市场收益率计算理论价格、麦考利/修正久期、DV01 与凸性，并以表格与曲线展示 ±0.25～±2.0 个百分点冲击下的价格变化。",
                      "ja": "市場利回りから理論価格、マコーレー/修正デュレーション、DV01、コンベクシティを計算し、±0.25〜±2.0ポイントの価格変化を表とカーブで示します。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "portfolio.html", "tool": True,
             "title": {"ko": "주식·채권·현금 자산배분 분석기", "en": "Stock, bond & cash allocation analyser",
                       "zh": "股票·债券·现金资产配置分析", "ja": "株式・債券・現金の資産配分分析"},
             "desc": {"ko": "비중·월 적립·기간·기대수익률·변동성으로 기대수익과 위험, 낙관·기준·비관 3가지 시나리오, -30% 충격 스트레스 테스트, 리밸런싱 금액을 계산합니다.",
                      "en": "Expected return and risk from weights, monthly saving, horizon and volatility, with three scenarios, a −30% shock stress test and rebalancing amounts.",
                      "zh": "以比重、每月投入、期限、预期收益与波动率计算预期收益与风险、三种情景、−30% 冲击压力测试与再平衡金额。",
                      "ja": "比率・毎月積立・期間・期待リターン・ボラティリティから期待リターンとリスク、3シナリオ、−30%ショックのストレステスト、リバランス金額を計算します。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "itlg.html", "tool": True,
             "title": {"ko": "ITLG 가짜 토큰 판별기 — Base·Solana 사칭 주소 확인·보유 수량 시나리오",
                       "en": "ITLG fake token checker — Base·Solana lookalike addresses & holdings scenario",
                       "zh": "ITLG 假代币识别器 — Base·Solana 仿冒地址核对·持有数量情景",
                       "ja": "ITLG 偽トークン判定ツール — Base・Solana 偽装アドレス確認・保有数量シナリオ"},
             "desc": {"ko": "InterLink Network $ITLG 주소·티커를 Base(0x36b6…5208)·Solana(DK8Q…pump, 5j4A…pump) 사칭 의심 토큰 3종과 즉시 대조하고, 공식 자산 Mined ITLG·oITLG·vITLG와 공식 클레임 포털 itlg.interlinklabs.ai의 차이, 2026년 11~12월 확인된 진행 현황, 사용자가 직접 입력한 가정 단가로 환산한 보유 수량 참고치, P2P 사기·특금법 주의 5단계 체크리스트를 제공합니다. 공식 상장일·가격은 2026-12-20 기준 미확정입니다.",
                      "en": "Checks an InterLink Network $ITLG address or ticker against three suspected lookalike tokens on Base (0x36b6…5208) and Solana (DK8Q…pump, 5j4A…pump), explains Mined ITLG, oITLG and vITLG and the official claim portal itlg.interlinklabs.ai, summarises the status confirmed in November–December 2026, calculates a holdings reference value from an assumed price you type in, and provides a five-step P2P scam and Korean AML checklist. No official listing date or price is confirmed as of 2026-12-20.",
                      "zh": "将 InterLink Network $ITLG 地址·代币代码与 Base（0x36b6…5208）·Solana（DK8Q…pump、5j4A…pump）的 3 个疑似仿冒代币即时比对，说明官方资产 Mined ITLG·oITLG·vITLG 与官方领取门户 itlg.interlinklabs.ai 的区别，整理 2026 年 11~12 月已确认的进展，按用户输入的假设单价计算持有数量参考值，并提供 P2P 诈骗·韩国特金法 5 步清单。官方上线日期·价格截至 2026-12-20 尚未确定。",
                      "ja": "InterLink Network $ITLG のアドレス・ティッカーを Base（0x36b6…5208）・Solana（DK8Q…pump、5j4A…pump）の偽装疑いトークン3種と即照合し、公式資産 Mined ITLG・oITLG・vITLG と公式クレームポータル itlg.interlinklabs.ai の違い、2026年11〜12月に確認された進捗、入力した仮定単価による保有数量の参考値、P2P 詐欺・特金法の注意5ステップを提供します。公式上場日・価格は 2026-12-20 時点で未確定です。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
        ],
    },
    {
        "id": "trade",
        "no": "03",
        "title": {"ko": "무역·조달·시황", "en": "Trade, procurement & markets",
                  "zh": "贸易·采购·行情", "ja": "貿易・調達・市況"},
        "desc": {"ko": "원료 값부터 조달청 입찰·기업 검증, 수출입 원가까지 한 흐름으로 이어 봅니다.",
                 "en": "From raw material prices to public procurement, company checks and landed cost.",
                 "zh": "从原材料价格到采购厅投标、企业验证、进出口成本，一条线看完。",
                 "ja": "原材料価格から調達庁入札、企業審査、輸出入原価まで一つの流れで。"},
        "items": [
            {"href": "biz.html#trade", "tool": True,
             "title": {"ko": "무역서식 3종 (PI·CI·PL)", "en": "Trade documents (PI · CI · PL)",
                       "zh": "贸易单据 3 种（PI · CI · PL）", "ja": "貿易書式 3 種（PI · CI · PL）"},
             "desc": {"ko": "견적송장(PI)·상업송장(CI)·포장명세서(PL)를 사업자 툴 ⑤ 무역서식 한 화면에서. 고른 서식이 바로 열리고 영문 A4 한 장으로 인쇄·PDF 저장합니다.",
                      "en": "Proforma invoice, commercial invoice and packing list on one screen in the business toolkit. Pick one and print or save it as a single A4 page.",
                      "zh": "形式发票、商业发票、装箱单都在商业工具第⑤页一屏。选中即打开，英文A4一页打印或存为PDF。",
                      "ja": "見積送り状・商業送り状・パッキングリストを事業者ツール⑤の1画面に。選ぶと開き、英文A4 1枚で印刷・PDF保存できます。"},
             "tag": {"ko": "무역서식", "en": "Trade forms", "zh": "贸易单据", "ja": "貿易書式"}},
            {"href": "freight.html", "tool": True,
             "title": {"ko": "해상운임·수입물류비 비교", "en": "Freight & landing cost calculator",
                       "zh": "海运运价·进口物流成本比较", "ja": "海上運賃・輸入物流コスト比較"},
             "desc": {"ko": "부산·인천 출발 20ft·40ft·HQ 견적을 선사 3~4곳 나란히. O/F·BAF·도착지 비용·내륙운송·통관까지 합산해 최저가·차액·톤당 단가를 계산합니다.",
                      "en": "Compare quotes from up to four carriers ex-Busan or Incheon — 20ft, 40ft and HQ — with O/F, BAF, destination charges, haulage and customs added up.",
                      "zh": "把釜山、仁川出发的20ft、40ft、HQ报价放在一起比较3~4家船公司，合计海运费、BAF、目的港费用、陆运与报关，算出最低价、差额与每吨成本。",
                      "ja": "釜山・仁川発の20ft・40ft・HQ見積を船社3〜4社で並べて比較。O/F・BAF・仕向地費用・陸送・通関を合計し、最安値と差額、トン当たり単価を計算します。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "sourcing.html", "tool": True,
             "title": {"ko": "글로벌 소싱·도착원가 계산기 (B2B·B2C·C2C)", "en": "Global sourcing & landed cost (B2B·B2C·C2C)",
                       "zh": "全球采购·到岸成本计算器（B2B·B2C·C2C）", "ja": "グローバル調達・着地原価計算（B2B·B2C·C2C）"},
             "desc": {"ko": "대량 수입(FCL·LCL·항공), 해외직구, 중고·한정판 거래를 한 화면에서. 관세·부가세·통관수수료·국내운송을 더한 집 앞 도착원가와 목록통관 150달러(미국 200달러) 판정, LookChem·1688·Amazon·eBay·메루카리 검색 바로가기.",
                      "en": "Bulk imports (FCL, LCL, air), overseas direct purchases and second-hand trades on one screen: duty, VAT, customs fees and haulage added into a delivered cost, with Korea's 150/200 USD list-clearance check and sourcing search shortcuts.",
                      "zh": "大宗进口（FCL·LCL·空运）、海淘直购、二手与限量交易一屏完成：合计关税、增值税、报关费与国内运输的到岸成本，并判定150美元（美国200美元）目录通关免税。",
                      "ja": "大口輸入（FCL・LCL・航空）、海外直購、中古・限定品取引を1画面で。関税・付加価値税・通関手数料・国内輸送を足した着地原価と、150ドル（米国200ドル）リスト通関の判定、調達検索の近道。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "mfg-cost.html", "tool": True,
             "title": {"ko": "제조·외주 원가 산출기 (직접생산 vs 외주가공)", "en": "Make-or-buy cost calculator (in-house vs outsourced)",
                       "zh": "自制·外协成本计算器（自主生产 vs 外协加工）", "ja": "内製・外注 原価計算（自社生産 vs 外注加工）"},
             "desc": {"ko": "사출 성형 제품을 직접 생산할 때와 외주가공할 때의 개당 원가를 나란히. 수지 12종 프리셋, 금형 상각·캐비티·사이클타임·불량률·후가공·물류, 손익분기 수량(BEP), 수량 구간별 단가, CSV·PDF 산출서.",
                      "en": "Unit cost of an injection-moulded part made in-house versus outsourced: 12 resin presets, mould amortisation, cavity and cycle time, defect rate, post-processing and freight, with break-even quantity, unit cost by volume, CSV and PDF sheet.",
                      "zh": "注塑件自主生产与外协加工的单件成本对比：12 种树脂预设、模具摊销、模穴与成型周期、不良率、后加工与物流，并有盈亏平衡数量、各数量区间单价、CSV·PDF 测算表。",
                      "ja": "射出成形品を自社生産する場合と外注加工する場合の1個あたり原価を並べて比較。樹脂12種プリセット、金型償却・キャビティ・サイクルタイム・不良率・後加工・物流に加え、損益分岐数量（BEP）、数量帯別単価、CSV・PDF計算書。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "resell.html", "tool": True,
             "title": {"ko": "해외직구·중고 리셀 마진 계산기", "en": "Resell margin calculator",
                       "zh": "海淘·二手转售利润计算器", "ja": "海外購入・中古リセール粗利計算"},
             "desc": {"ko": "매입가·배송비·관부가세·플랫폼 수수료·택배비를 넣으면 예상 정산액, 순수익, 마진율(ROI), 손익분기 매입가가 실시간으로 나옵니다. 크림·번개장터·네이버·당근·무신사 유즈드를 같은 판매가로 나란히 비교하고, 목표 마진을 내는 판매가까지 계산합니다.",
                      "en": "Enter the purchase price, shipping, duty and VAT, platform fee and courier fee to get the expected settlement, net profit, return on cost and break-even purchase price in real time, with KREAM, Bunjang, Naver, Danggeun and Musinsa Used compared at the same sale price.",
                      "zh": "输入采购价、运费、关税与增值税、平台手续费和快递费，实时得出预计结算额、净利润、成本回报率与盈亏平衡采购价，并在同一售价下比较 KREAM、闪电市场、Naver、Danggeun 与 Musinsa Used。",
                      "ja": "仕入価格・送料・関税と付加価値税・手数料・宅配料を入れると、見込み精算額・純利益・コスト利益率・損益分岐の仕入価格がすぐ出ます。KREAM・バンジャン・Naver・タンジュン・Musinsa Usedを同じ販売価格で比較できます。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "market.html",
             "title": {"ko": "원자재·환율 시황판", "en": "Commodities & FX board",
                       "zh": "原材料·汇率行情板", "ja": "原材料・為替市況板"},
             "desc": {"ko": "유가·환율·금속·석유화학·해상운임·곡물 38종을 일간·주간·월간·연간으로.",
                      "en": "Oil, FX, metals, petrochemicals, freight and grain — 38 series by day, week, month and year.",
                      "zh": "原油、汇率、金属、石化、海运运价、谷物等38个品种，按日·周·月·年查看。",
                      "ja": "原油・為替・金属・石化・海運運賃・穀物38品目を日次・週次・月次・年次で。"},
             "tag": {"ko": "매일 갱신", "en": "Updated daily", "zh": "每日更新", "ja": "毎日更新"}},
            {"href": "global.html#portal",
             "title": {"ko": "조달청·기업검증 포털", "en": "Procurement & company checks",
                       "zh": "采购厅·企业验证门户", "ja": "調達庁・企業審査ポータル"},
             "desc": {"ko": "조달청 비축 방출가, 미국·중국·일본·EU 사업자 조회, 관세율·선적 휴무일.",
                      "en": "Korea's stockpile release prices, business-registry checks for the US, China, Japan and the EU, tariff rates and shipping holidays.",
                      "zh": "采购厅储备投放价，美国·中国·日本·EU 企业登记查询，关税税率与装运休假日。",
                      "ja": "調達庁の備蓄放出価格、米・中・日・EUの事業者照会、関税率・船積み休日。"},
             "tag": {"ko": "3번 탭", "en": "Tab 3", "zh": "第3个标签", "ja": "3番目のタブ"}},
            {"href": "global.html#email",
             "title": {"ko": "무역 이메일 자동 작성", "en": "Trade email writer",
                       "zh": "贸易邮件撰写", "ja": "貿易メール作成"},
             "desc": {"ko": "인콰이어리·견적·단가 협상·선적 독촉·클레임 9종을 4개국어 원어로.",
                      "en": "Inquiry, quotation, price negotiation, shipping reminder and claim — nine situations in four languages.",
                      "zh": "询价、报价、议价、催运、索赔等9种场景，4种语言原文。",
                      "ja": "引き合い・見積・価格交渉・船積み催促・クレームの9場面を4か国語の原文で。"},
             "tag": {"ko": "1번 탭", "en": "Tab 1", "zh": "第1个标签", "ja": "1番目のタブ"}},
            {"href": "global.html#trip",
             "title": {"ko": "출장 허브", "en": "Business trip hub", "zh": "出差中心", "ja": "出張ハブ"},
             "desc": {"ko": "출장지 13곳의 일비·면세 한도·단위 환산·호텔·항공 링크.",
                      "en": "Per-diem, duty-free limits, unit conversion, hotel and flight links for 13 destinations.",
                      "zh": "13个出差地的日津贴、免税额度、单位换算与酒店·航班链接。",
                      "ja": "出張先13か所の日当・免税限度・単位換算・ホテル・航空券リンク。"},
             "tag": {"ko": "2번 탭", "en": "Tab 2", "zh": "第2个标签", "ja": "2番目のタブ"}},
            {"href": "biz.html#cost", "tool": True,
             "title": {"ko": "마진·원가·자금 계산기", "en": "Margin, cost & cash calculator",
                       "zh": "利润·成本·资金计算器", "ja": "粗利・原価・資金計算"},
             "desc": {"ko": "수출입 마진, 원가 구성, 손익분기, 자금 회수 기간을 한 화면에서.",
                      "en": "Export margin, cost build-up, break-even point and cash payback on one screen.",
                      "zh": "出口利润、成本构成、盈亏平衡、资金回收期，一屏算完。",
                      "ja": "輸出粗利、原価構成、損益分岐、資金回収期間を1画面で。"},
             "tag": {"ko": "계산기 4종", "en": "4 calculators", "zh": "4种计算器", "ja": "計算4種"}},
            {"href": "biz.html", "tool": True,
             "title": {"ko": "견적서·거래명세서·수출서류", "en": "Quotation, invoice & shipping documents",
                       "zh": "报价单·交易明细·出口单据", "ja": "見積書・取引明細・輸出書類"},
             "desc": {"ko": "견적서·인보이스·거래명세서·B/L 지시서 등 9종을 자동으로 채웁니다.",
                      "en": "Quotation, invoice, statement of transaction and B/L instruction — nine templates filled for you.",
                      "zh": "报价单、发票、交易明细、B/L 指示书等9种自动填写。",
                      "ja": "見積書・インボイス・取引明細・B/L指示書など9種を自動作成。"},
             "tag": {"ko": "서류 9종", "en": "9 documents", "zh": "9种单据", "ja": "書類9種"}},
            {"href": "seller.html", "tool": True,
             "title": {"ko": "셀러·마케터 툴", "en": "Seller & marketer tools",
                       "zh": "卖家·营销工具", "ja": "セラー・マーケター向けツール"},
             "desc": {"ko": "스마트스토어 썸네일·상세페이지 860·SEO 분석·QR/UTM 링크.",
                      "en": "Smart Store thumbnails, 860px detail pages, SEO analysis, QR and UTM links.",
                      "zh": "智能商店缩略图、860px 详情页、SEO 分析、QR·UTM。",
                      "ja": "スマートストアのサムネイル、860px詳細ページ、SEO分析、QR・UTM。"},
             "tag": {"ko": "4종", "en": "4 tools", "zh": "4种", "ja": "4種"}},
            {"href": "exhibitions.html",
             "title": {"ko": "글로벌 전시회 캘린더", "en": "Global exhibition calendar",
                       "zh": "全球展会日历", "ja": "世界の展示会カレンダー"},
             "desc": {"ko": "61개 전시회 일정과 KOTRA 한국관 모집 기간·GEP 링크.",
                      "en": "61 trade fairs with KOTRA Korea Pavilion recruitment windows and GEP links.",
                      "zh": "61个展会日程，含 KOTRA 韩国馆招募期与 GEP 链接。",
                      "ja": "61件の展示会日程とKOTRA韓国館募集期間・GEPリンク。"},
             "tag": {"ko": "61건", "en": "61 fairs", "zh": "61个展会", "ja": "61件"}},
            {"href": "trade-directory.html", "tool": True,
             "title": {"ko": "무역 조회 사이트 30선", "en": "Trade lookup sites (30)",
                       "zh": "贸易查询网站 30 选", "ja": "貿易照会サイト30選"},
             "desc": {"ko": "관세·원산지·바이어·물류·지재권 조회 창구 — 공식 사이트 30곳과 국내 2곳.",
                      "en": "Customs, origin, buyer, logistics and IP lookup — 30 official sites plus 2 in Korea.",
                      "zh": "关税·原产地·买家·物流·知识产权查询入口 — 30个官方站点加韩国2个。",
                      "ja": "関税・原産地・バイヤー・物流・知財の照会先 — 公式30サイトと韓国2サイト。"},
             "tag": {"ko": "30곳", "en": "30 sites", "zh": "30 个", "ja": "30サイト"}},
            {"href": "trade-sites-36.html", "tool": True,
             "title": {"ko": "바이어 발굴 사이트 36선", "en": "Buyer-finding sites (36)",
                       "zh": "客户开发网站 36 选", "ja": "バイヤー開拓サイト36選"},
             "desc": {"ko": "수입 이력·법인 검증·B2B 디렉터리·광고 분석 36곳과 6단계 발굴 순서.",
                      "en": "Import records, company checks, B2B directories and ad research — 36 sites in six steps.",
                      "zh": "进口记录、企业核查、B2B 名录与广告分析 36 个网站，附 6 步开发顺序。",
                      "ja": "輸入履歴・企業確認・B2B名鑑・広告分析の36サイトと6段階の開拓手順。"},
             "tag": {"ko": "36곳", "en": "36 sites", "zh": "36 个", "ja": "36サイト"}},
        ],
    },
    {
        "id": "life",
        "no": "04",
        "title": {"ko": "세무·법률·툴", "en": "Tax, law & tools",
                  "zh": "税务·法律·工具", "ja": "税務・法律・ツール"},
        "desc": {"ko": "세금과 급여, 계약서와 내용증명, 생활 서식과 리뷰 응대까지.",
                 "en": "Taxes and payroll, contracts and demand letters, everyday forms and review replies.",
                 "zh": "税金与工资、合同与催告书、日常表单与评论回复。",
                 "ja": "税金と給与、契約書と内容証明、日常の書式とレビュー返信。"},
        "items": [
            {"href": "tax.html", "tool": True,
             "title": {"ko": "세금·연봉·건보 계산기", "en": "Tax, salary & health insurance",
                       "zh": "税金·年薪·健康保险", "ja": "税金・年収・社会保険"},
             "desc": {"ko": "종합소득세·부가세·4대보험·연봉 실수령액을 2027 기준으로.",
                      "en": "Income tax, VAT, the four social insurances and take-home pay on 2027 rules.",
                      "zh": "按2027年标准计算综合所得税、增值税、四大保险与实发工资。",
                      "ja": "2027年基準で所得税・消費税・4大保険・手取りを計算。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "salary.html", "tool": True,
             "title": {"ko": "급여·최저임금·4대보험", "en": "Payroll, minimum wage & insurance",
                       "zh": "工资·最低工资·四大保险", "ja": "給与・最低賃金・社会保険"},
             "desc": {"ko": "2027 최저임금 10,700원, 연차·퇴직금·국민연금·실업급여.",
                      "en": "The 2027 minimum wage of 10,700 won, annual leave, severance, national pension and unemployment benefit.",
                      "zh": "2027年最低工资10,700韩元，年假、退职金、国民年金与失业金。",
                      "ja": "2027年最低賃金10,700ウォン、有給休暇・退職金・国民年金・失業給付。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "insurance.html", "tool": True,
             "title": {"ko": "실손·자동차보험 계산기", "en": "Indemnity & car insurance",
                       "zh": "实损·车险计算器", "ja": "実損・自動車保険計算"},
             "desc": {"ko": "실손 유지·4세대·5세대 전환 손익, 청구 서류 체크리스트, 자차 vs 자비.",
                      "en": "Keep or switch to 4th/5th generation indemnity, claim-document checklists, own-damage versus paying yourself.",
                      "zh": "实损维持与第四·五代转换损益、理赔材料清单、车损险与自费比较。",
                      "ja": "実損の維持・第4/第5世代への切替損益、請求書類チェック、車両保険と自費の比較。"},
             "tag": {"ko": "계산기", "en": "Calculator", "zh": "计算器", "ja": "計算"}},
            {"href": "law.html",
             "title": {"ko": "법률·계약서·내용증명", "en": "Contracts & demand letters",
                       "zh": "法律·合同·催告书", "ja": "法律・契約書・内容証明"},
             "desc": {"ko": "계약 조항 검토, 내용증명 문안, 소액소송 절차와 근거 법령.",
                      "en": "Contract clause review, demand-letter wording, small-claims procedure and the statutes behind them.",
                      "zh": "合同条款审查、催告书文案、小额诉讼程序与依据法条。",
                      "ja": "契約条項の確認、内容証明の文案、少額訴訟の手続きと根拠法令。"},
             "tag": {"ko": "안내", "en": "Reference", "zh": "指南", "ja": "案内"}},
            {"href": "forms.html", "tool": True,
             "title": {"ko": "서식·전자서명 138종", "en": "Forms & e-signature (138)",
                       "zh": "表单·电子签名 138种", "ja": "書式・電子署名 138種"},
             "desc": {"ko": "근로계약서부터 B/L 지시서까지, 손글씨 서명·도장·A4 PDF 저장.",
                      "en": "Employment contracts to B/L instructions, with handwritten signature, seal and A4 PDF export.",
                      "zh": "从劳动合同到 B/L 指示书，手写签名、印章与 A4 PDF 保存。",
                      "ja": "労働契約書からB/L指示書まで、手書き署名・印鑑・A4 PDF保存。"},
             "tag": {"ko": "138종", "en": "138 forms", "zh": "138种", "ja": "138種"}},
            {"href": "review-reply.html", "tool": True,
             "title": {"ko": "리뷰 답글 생성기", "en": "Review reply generator",
                       "zh": "评论回复生成器", "ja": "レビュー返信ジェネレーター"},
             "desc": {"ko": "손님 리뷰를 붙여 넣고 업종·별점·말투만 고르면 네이버 플레이스·배달앱·구글맵에 바로 붙일 답글 3종(짧은형·표준형·재방문 유도형)을 만듭니다. 1~3점 컴플레인 대응 포함.",
                      "en": "Paste a customer review, pick the business, rating and tone, and get three ready-to-post replies for Naver Place, delivery apps and Google Maps, including complaint handling.",
                      "zh": "粘贴顾客评价并选择行业、星级与语气，即可生成三种可直接发布的回复（简短型、标准型、引导再次光临型），含一至三星投诉应对。",
                      "ja": "お客様のレビューを貼り、業種・星の数・口調を選ぶだけで、ネイバープレイス・出前アプリ・Googleマップにそのまま使える返信3種（短め・標準・再来店誘導）を作ります。低評価クレーム対応も。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
        ],
    },
    {
        "id": "creator",
        "no": "05",
        "title": {"ko": "크리에이터·라이프", "en": "Creator & life",
                  "zh": "创作者·生活", "ja": "クリエイター・生活"},
        "desc": {"ko": "만세력과 로또, AI 음악, 블로그·쇼츠 스튜디오, 스타일 추천, 추천 상품까지 — 만들고 즐기는 도구.",
                 "en": "Saju charts and lotto, AI music, the blog and Shorts studio, style picks and recommended gear — tools to make and enjoy.",
                 "zh": "四柱排盘与彩票、AI 音乐、博客·短视频工作室、穿搭推荐与推荐商品——创作与生活工具。",
                 "ja": "四柱推命とロト、AI音楽、ブログ・ショート制作、スタイル提案、おすすめ商品まで——作って楽しむツール。"},
        "items": [
            {"href": "saju.html", "tool": True,
             "title": {"ko": "무료 만세력·신년운세", "en": "Saju & new-year fortune",
                       "zh": "四柱·新年运势", "ja": "四柱推命・新年占い"},
             "desc": {"ko": "사주팔자와 2027 정미년 신년운세를 무료로 봅니다.",
                      "en": "A free four-pillars reading and a 2027 new-year forecast.",
                      "zh": "免费查看四柱八字与2027丁未年运势。",
                      "ja": "四柱八字と2027丁未年の運勢を無料で。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "lotto.html", "tool": True,
             "title": {"ko": "로또 번호 생성기", "en": "Lotto number generator",
                       "zh": "彩票号码生成器", "ja": "ロト番号生成器"},
             "desc": {"ko": "동행복권 1~1251회 실데이터 기반, 매주 토요일 자동 갱신.",
                      "en": "Built on 1,251 real draws and refreshed every Saturday.",
                      "zh": "基于1,251期真实数据，每周六自动更新。",
                      "ja": "1,251回の実データに基づき、毎週土曜に自動更新。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "sea.html", "tool": True,
             "title": {"ko": "SEA (세아) 공식 아티스트 사이트", "en": "SEA — official artist site",
                       "zh": "SEA 官方艺人网站", "ja": "SEA（セア）公式アーティストサイト"},
             "desc": {"ko": "서울의 밤을 노래하는 AI 버추얼 싱어 SEA(세아)의 26곡 디스코그래피·최신 OST·뮤직비디오와 쇼츠, 숏폼 드라마 80부작 세계관과 네이버 웹소설, 공식 SNS를 한 화면에.",
                      "en": "The AI virtual singer who sings the nights of Seoul — a 26-song discography, the latest OST, music videos and shorts, an 80-episode short-form drama world and the Naver web novel, in one place.",
                      "zh": "歌唱首尔之夜的AI虚拟歌手SEA——26首作品、最新OST、音乐视频与短视频、80集短剧的世界观与Naver网络小说、官方SNS，一屏看完。",
                      "ja": "ソウルの夜を歌うAIバーチャルシンガーSEAの26曲ディスコグラフィー・最新OST・ミュージックビデオとショート、ショートドラマ80話の世界観とNaverウェブ小説、公式SNSをひとつの画面に。"},
             "tag": {"ko": "아티스트", "en": "Artist", "zh": "艺人", "ja": "アーティスト"}},
            {"href": "music.html", "tool": True,
             "title": {"ko": "AI 음악 가사·프롬프트 생성기", "en": "AI music & lyric prompt generator",
                       "zh": "AI 音乐·歌词提示词生成器", "ja": "AI音楽・歌詞プロンプト生成"},
             "desc": {"ko": "장르·분위기·템포·보컬을 고르면 Suno·Flow Music용 영문 스타일 태그와 Verse/Chorus 가사를 바로 복사하게.",
                      "en": "Pick genre, mood, tempo and vocal and copy English style tags plus Verse/Chorus lyrics for Suno and Flow Music.",
                      "zh": "选好曲风、氛围、速度与唱腔，即可复制 Suno、Flow Music 用的英文风格标签和主歌/副歌歌词。",
                      "ja": "ジャンル・雰囲気・テンポ・ボーカルを選ぶと、Suno・Flow Music用の英語スタイルタグとVerse/Chorus歌詞をすぐコピーできます。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "creator.html", "tool": True,
             "title": {"ko": "블로그·유튜브 콘텐츠 스튜디오", "en": "Blog & Shorts content studio",
                       "zh": "博客·短视频内容工作室", "ja": "ブログ・ショート制作スタジオ"},
             "desc": {"ko": "주제 한 줄로 고RPM 블로그 HTML과 세로 쇼츠 영상(.webm)·자막(.srt)을 만들고, 내 Blogger·YouTube 계정으로 바로 올립니다.",
                      "en": "One topic becomes high-RPM blog HTML plus a vertical Shorts video (.webm) and subtitles (.srt), then posts to your own Blogger and YouTube.",
                      "zh": "一行主题即可生成高 RPM 博客 HTML、竖屏短视频（.webm）与字幕（.srt），并直接发布到自己的 Blogger、YouTube。",
                      "ja": "テーマ1行で高RPMブログHTMLと縦型ショート動画（.webm）・字幕（.srt）を作り、自分のBlogger・YouTubeへそのまま投稿できます。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "visa-work.html", "tool": True,
             "title": {"ko": "외국인 한국 취업 비자·급여 계산기", "en": "Korea visa & payroll calculators for foreign workers",
                       "zh": "外国人韩国就业签证·工资计算器", "ja": "外国人の韓国就労ビザ・給与計算機"},
             "desc": {"ko": "F-2-7 점수 자가진단, E-7 임금요건 확인, 2026년 4대보험·세후 월급·퇴직금, 단일세율 19%와 누진세 비교를 한 화면에서 계산합니다.",
                      "en": "F-2-7 points self-check, E-7 salary requirements, 2026 take-home pay with the four social insurances, severance pay and a flat 19% versus progressive tax comparison in one place.",
                      "zh": "一页完成 F-2-7 积分自检、E-7 工资条件确认、2026 年四大保险·税后工资·退职金，以及单一税率 19% 与累进税的比较。",
                      "ja": "F-2-7 点数の自己診断、E-7 賃金要件の確認、2026年の社会保険・手取り・退職金、一律19%と累進課税の比較を1画面で。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "health-dependent.html", "tool": True,
             "title": {"ko": "건강보험 피부양자 자격 계산기 — 소득 2,000만원·재산 5.4억 탈락 판정", "en": "Korea health insurance dependent status — income ₩20m and property tax base limits",
                       "zh": "韩国健康保险被抚养人资格 — 收入2,000万韩元·财产5.4亿判定", "ja": "韓国 健康保険 被扶養者資格 — 所得2,000万ウォン・財産5.4億の判定"},
             "desc": {"ko": "소득 합계 2,000만원·사업소득 요건·재산 과표 5.4억·9억(형제자매 1.8억)·관계·동거별 부양요건으로 피부양자 자격을 판정하고, 탈락 시 지역가입자 소득분 보험료(2026년 7.19%)와 90일 신고기한을 안내합니다.",
                      "en": "Checks dependent status against the ₩20m income limit, the business income rule, the ₩540m/₩900m property tax base (₩180m for siblings) and the relationship and household support test, with the regional premium on this income and the 90-day filing window.",
                      "zh": "按收入合计2,000万韩元、事业收入条件、财产课税标准5.4亿/9亿（兄弟姐妹1.8亿）以及关系·同居抚养条件判定被抚养人资格，并给出转为地区参保人时的收入部分保险费（2026年7.19%）与90日申报期限。",
                      "ja": "所得合計2,000万ウォン、事業所得要件、財産課税標準5.4億・9億（兄弟姉妹1.8億）、関係・同居別の扶養要件で被扶養者資格を判定し、資格喪失時の地域加入者の所得分保険料（2026年7.19%）と90日の届出期限を示します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "car-tax.html", "tool": True,
             "title": {"ko": "자동차세 계산기 — 12월 2기분·차령 경감·1월 연납 절감액", "en": "Korea car tax calculator — December bill, age reduction and January prepayment",
                       "zh": "韩国汽车税计算器 — 12月第二期·车龄减免·1月年缴", "ja": "韓国 自動車税計算機 — 12月第2期・車齢減免・1月年納"},
             "desc": {"ko": "배기량과 최초 등록 연월로 차령 3년부터 5%씩 경감(12년 50%)과 지방교육세 30%를 반영해 12월 제2기분 고지 예상액, 1년치 총액, 1월 연납 절감액(약 4.58%)을 계산합니다. 연세액 10만 원 이하 차량의 6월 전액 부과도 판정합니다.",
                      "en": "Enter engine capacity and first registration date to get the December bill, the full-year total and the January prepayment saving (about 4.58%), with the 5% a year age reduction from year 3, the 50% cap at year 12 and the 30% local education tax applied.",
                      "zh": "输入排量与首次登记年月，结合车龄3年起每年5%减免（12年50%）与地方教育税30%，计算12月第二期账单、全年总额与1月年缴节省额（约4.58%），并判定年税额10万韩元以下车辆的6月全额征收。",
                      "ja": "排気量と初度登録年月から、車齢3年目以降年5%の減免（12年で50%）と地方教育税30%を反映し、12月第2期の請求見込み・年間総額・1月年納の節約額（約4.58%）を計算します。年税額10万ウォン以下の6月一括課税も判定します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "card-deduction.html", "tool": True,
             "title": {"ko": "신용카드 등 소득공제 계산기 — 2026년 문턱·자녀 가산 한도·12월 카드 전략", "en": "Korea card income deduction calculator — 2026 threshold, child add-on and December strategy",
                       "zh": "韩国信用卡所得扣除计算器 — 2026年门槛·子女加算限额·12月策略", "ja": "韓国 カード所得控除計算機 — 2026年のしきい値・子加算限度・12月の戦略"},
             "desc": {"ko": "총급여의 25%(최저사용금액)를 넘긴 카드 사용액에 신용카드 15%·체크·현금영수증 30%·전통시장·대중교통 40%를 적용하고, 기본한도(300만원, 자녀등 1명 350만·2명 이상 400만)와 추가한도(300만원)를 적용해 2026년 소득공제액과 12월에 결제수단을 바꿀 때 늘어나는 공제액·필요 결제액을 계산합니다.",
                      "en": "Applies 15% (credit card), 30% (debit and cash receipts) and 40% (traditional market, transit) to spending above 25% of gross salary, then the ₩3m base limit (₩3.5m/₩4m with children) and the ₩3m extra limit, to give the 2026 deduction plus how much extra deduction each December payment switch earns.",
                      "zh": "对超过总工资25%的刷卡消费适用信用卡15%、借记卡·现金收据30%、传统市场·公共交通40%，再适用基本限额（300万韩元，有子女1名350万、2名以上400万）与追加限额（300万韩元），计算2026年所得扣除额以及12月更换支付方式可增加的扣除额与所需支出。",
                      "ja": "総給与の25%を超えたカード利用分にクレジット15%・デビット/現金領収書30%・伝統市場/公共交通40%を適用し、基本限度（300万ウォン、子1人350万・2人以上400万）と追加限度（300万ウォン）を適用して、2026年の所得控除額と12月に支払手段を変えたとき増える控除額・必要な支出額を計算します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "cbam-calculator.html", "tool": True,
             "title": {"ko": "EU CBAM 인증서 비용 계산기 — 기본값 vs 실측, 2026~2034", "en": "EU CBAM certificate cost calculator (2026-2034)",
                       "zh": "EU CBAM 证书成本计算器（2026~2034）", "ja": "EU CBAM 証明書コスト計算機（2026〜2034）"},
             "desc": {"ko": "기본값 마크업과 무상할당 계수(2026년 97.5%→2034년 0%), 2026년 분기별 인증서 가격을 반영해 톤당·연간 CBAM 청구서와 검증비 손익분기, 50톤 면제 여부를 계산합니다.",
                      "en": "Default-value mark-ups, the free-allocation factor (97.5% in 2026 to 0% in 2034) and the 2026 quarterly certificate prices are applied to give the CBAM bill per tonne and per year, the verification break-even and the 50-tonne exemption test.",
                      "zh": "结合默认值加成、免费配额系数（2026年97.5%至2034年0%）与2026年季度证书价格，计算每吨·全年CBAM账单、核查费盈亏平衡与50吨豁免判定。",
                      "ja": "デフォルト値の加算と無償割当係数（2026年97.5%→2034年0%）、2026年の四半期証明書価格を反映し、1トン・年間のCBAM請求額、検証費の損益分岐、50トン免除判定を計算します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "jeonse-guarantee.html", "tool": True,
             "title": {"ko": "전세보증보험 보증료 계산기 — 가입한도·공시가 126%·HUG·HF·SGI 비교",
                       "en": "Korea jeonse deposit guarantee calculator — HUG·HF·SGI limits and premiums",
                       "zh": "韩国全租保证金保证计算器 — HUG·HF·SGI限额与保险费",
                       "ja": "韓国チョンセ保証料計算機 — 加入限度・公示価格126%・HUG・HF・SGI比較"},
             "desc": {"ko": "주택가격×90%에서 선순위채권을 뺀 보증한도와 공시가격 140%×90%=126% 룰을 판정하고, HUG 0.097~0.211%·HF 0.04~0.18%·SGI 0.229~0.260% 요율로 세 기관의 보증료를 비교합니다. 사회배려 할인 60%·40%, 전자계약 3%, 선순위 50% 초과 시 10% 할증도 반영합니다.",
                      "en": "Judges the guarantee limit (90% of the house price minus senior claims) and the 126% official-value rule, then compares HUG 0.097–0.211%, HF 0.04–0.18% and SGI 0.229–0.260% premiums, with the 60%/40% social discounts, 3% e-contract discount and 10% senior-claim surcharge.",
                      "zh": "判定房价×90%减去优先债权后的保证限额与公示价140%×90%=126%规则，并按 HUG 0.097~0.211%、HF 0.04~0.18%、SGI 0.229~0.260% 费率比较三家机构的保险费，同时反映60%·40%社会关怀折扣、3%电子合同折扣与优先债权超过50%时加收10%。",
                      "ja": "住宅価格×90%から先順位債権を差し引いた保証限度と公示価格140%×90%=126%ルールを判定し、HUG 0.097〜0.211%・HF 0.04〜0.18%・SGI 0.229〜0.260%の料率で三機関の保証料を比較します。社会配慮割引60%・40%、電子契約3%、先順位50%超過時の10%割増も反映します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "child-tax-credit.html", "tool": True,
             "title": {"ko": "자녀세액공제 계산기 — 9세 이상 25·55·95만·출산·입양 30·50·70만·2017년생 제외",
                       "en": "Korea child & birth tax credit calculator — age 9+, ₩250k/₩550k/₩950k, 2017-born excluded",
                       "zh": "韩国子女·生育税额扣除计算器 — 9岁以上25·55·95万·2017年生除外",
                       "ja": "韓国 子・出産 税額控除計算機 — 9歳以上25・55・95万・2017年生除外"},
             "desc": {"ko": "2026년 귀속 자녀세액공제를 계산합니다. 9세 이상(2016년 이전 출생) 1명 25만·2명 55만·3명 이상 95만 원, 2017년생 제외, 2026년 출산·입양(첫째 30·둘째 50·셋째 70만 원)·혼인세액공제 50만 원(2026년 마지막), 남은 산출세액 한도와 지방소득세 10%까지 반영합니다.",
                      "en": "Calculates the 2026 child tax credit: ₩250k for one child aged 9+, ₩550k for two, ₩950k for three; children born in 2017 excluded; birth/adoption credit (₩300k/₩500k/₩700k, last year 2026), marriage credit ₩500k (2026 only), remaining-tax cap and 10% local income tax.",
                      "zh": "计算2026年归属的子女税额扣除：9岁以上（2016年以前出生）1名25万·2名55万·3名以上95万韩元，2017年生除外；2026年生育·收养（第一胎30万·第二胎50万·第三胎70万韩元）与结婚税额扣除50万韩元（2026年为最后一年），并反映剩余应纳税额上限与地方所得税10%。",
                      "ja": "2026年帰属の子の税額控除を計算します。9歳以上（2016年以前の出生）1人25万・2人55万・3人以上95万ウォン、2017年生は除外、2026年の出生・養子縁組（第1子30万・第2子50万・第3子70万ウォン）・婚姻税額控除50万ウォン（2026年が最後）、残りの算出税額の上限と地方所得税10%まで反映します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "education-credit.html", "tool": True,
             "title": {"ko": "교육비 세액공제 계산기 — 자녀 300만·900만 한도·초등 예능학원·학자금대출",
                       "en": "Korea education expense tax credit calculator — child caps ₩3m/₩9m, arts academy, student loans",
                       "zh": "韩国教育费税额扣除计算器 — 子女300万·900万限额·小学才艺学院·助学贷款",
                       "ja": "韓国 教育費税額控除計算機 — 子300万・900万限度・小学低学年の芸能学院・学資ローン"},
             "desc": {"ko": "2026년 귀속 교육비 세액공제를 계산합니다. 15%(지방세 포함 16.5%), 취학 전·초·중·고 1명당 300만 원, 대학생 1명당 900만 원, 본인 대학원·직업훈련·학자금대출 원리금은 한도 없음, 2026년 소득요건 폐지·초등 저학년 예능학원·체육시설 수강료, 교복 50만·현장체험학습 30만, 남은 소득세 한도와 표준세액공제 13만 원 비교.",
                      "en": "Calculates the 2026 education expense tax credit: 15% (16.5% with local tax), ₩3m per pre-school/elementary/middle/high student, ₩9m per university student, no cap for your own college, vocational training and student-loan repayments, the 2026 removal of the income requirement, arts academy and sports fees for lower elementary students, uniform ₩500k and field-trip ₩300k caps, the remaining-tax cap and a comparison with the ₩130,000 standard credit.",
                      "zh": "计算2026年教育费税额扣除：15%（含地方税16.5%），学龄前·中小学每人300万韩元、大学生每人900万韩元，本人大学·研究生·职业培训·助学贷款还本付息无上限，2026年所得要件废除、小学低年级才艺学院·体育设施学费，校服50万·现场体验学习30万，剩余所得税限额及与标准税额扣除13万韩元比较。",
                      "ja": "2026年帰属の教育費税額控除を計算します。15%（地方税込み16.5%）、就学前・小・中・高は1名300万ウォン、大学生は1名900万ウォン、本人の大学・大学院・職業訓練・学資ローンの元利金は限度なし、2026年の所得要件廃止・小学低学年の芸能学院・体育施設受講料、制服50万・現場体験学習30万、残余所得税の限度と標準税額控除13万ウォンの比較まで。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "donation-credit.html", "tool": True,
             "title": {"ko": "기부금 세액공제 계산기 — 12월 31일 마감·고향사랑 40%·10년 이월공제",
                       "en": "Korea donation tax credit calculator — Dec 31 deadline, Hometown Love 40%, 10-year carryover",
                       "zh": "韩国捐赠税额扣除计算器 — 12月31日截止·故乡爱心40%·10年结转",
                       "ja": "韓国 寄付金税額控除計算機 — 12月31日締切・故郷愛40%・10年繰越"},
             "desc": {"ko": "특례·우리사주·일반기부금 합계 1,000만 원까지 15%·초과분 30%, 정치자금 10만 원까지 100/110·15%·25%, 고향사랑 10만~20만 원 40%(2026년 신설), 총급여에서 근로소득금액·종류별 한도를 계산하고 2016~2025년 이월분(2021~2022년 20%/35%, 2024년 15%/30%/40%)까지 반영합니다.",
                      "en": "Calculates the 2026 donation tax credit: 15% up to ₩10m and 30% above for special, employee-stock and general donations; 100/110 up to ₩100k and 15%/25% for political funds; 40% for Hometown Love donations from ₩100k to ₩200k (new in 2026); with earned income limits and 10-year carryover rates (2021–22: 20%/35%, 2024: 15%/30%/40%).",
                      "zh": "计算2026年捐赠税额扣除：特例·员工持股·一般捐赠合计1,000万韩元以下15%、超过30%，政治资金10万韩元以下100/110·15%·25%，故乡爱心10万~20万韩元40%（2026年新增），并按劳动所得计算各类限额及2016~2025年结转分（2021~22年20%/35%、2024年15%/30%/40%）。",
                      "ja": "2026年の寄付金税額控除を計算します。特例・従業員持株・一般寄付は合計1,000万ウォンまで15%・超過分30%、政治資金は10万ウォンまで100/110・15%・25%、故郷愛寄付は10万〜20万ウォン40%（2026年新設）。勤労所得から種類別限度と2016〜2025年の繰越分（2021〜22年20%/35%、2024年15%/30%/40%）まで反映します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "pension-credit.html", "tool": True,
             "title": {"ko": "연금저축·IRP 세액공제 계산기 — 12월 31일 마감·남은 한도·ISA 만기 전환·결정세액 한도",
                       "en": "Korea pension & IRP tax credit calculator — Dec 31 deadline, remaining room, ISA transfer",
                       "zh": "韩国养老储蓄·IRP税额扣除计算器 — 12月31日截止·剩余限额·ISA到期转换",
                       "ja": "韓国 年金貯蓄・IRP税額控除計算機 — 12月31日締切・残り限度・ISA満期転換"},
             "desc": {"ko": "연금저축 600만 원·합산 900만 원 한도로 2026년 연금계좌 세액공제를 계산합니다. 총급여 5,500만 원 이하(종합소득금액 4,500만 원 이하) 15%·초과 12%(지방세 포함 16.5%·13.2%), ISA 만기 전환 추가 한도(전환금액의 10%, 최대 300만 원), 12월 31일까지 남은 한도와 추가 절감액, 남은 소득세 한도(최후순위), 2027년 청년 IRP 15% 개정안까지 한 화면에 담았습니다.",
                      "en": "Calculates the 2026 pension account tax credit within the ₩6m pension savings and ₩9m combined caps: 15% or 12% (16.5%·13.2% with local tax), the ISA maturity transfer extra allowance (10%, up to ₩3m), the room left until December 31, the remaining-tax cap applied last, and the 2027 young-adult IRP 15% amendment.",
                      "zh": "以养老储蓄600万韩元·合计900万韩元为限，计算2026年养老账户税额扣除。总年薪5,500万韩元以下（综合所得4,500万以下）15%、超过12%（含地方税16.5%·13.2%），ISA到期转换追加限额（转换额的10%，最多300万韩元），至12月31日的剩余限额与追加节税，剩余所得税限额（最末顺位）以及2027年青年IRP 15%修订案。",
                      "ja": "年金貯蓄600万ウォン・合算900万ウォンの限度で2026年の年金口座税額控除を計算します。総給与5,500万ウォン以下（総合所得4,500万以下）15%・超は12%（地方税込み16.5%・13.2%）、ISA満期転換の追加限度（転換額の10%、最大300万ウォン）、12月31日までの残り限度と追加節税、残余所得税の限度（最下位）、2027年の青年IRP 15%改正案までを一画面にまとめました。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "rent-credit.html", "tool": True,
             "title": {"ko": "월세 세액공제 계산기 — 전입일 일할·주말부부 배우자·2027년 1,400만 원 한도",
                       "en": "Korea monthly rent tax credit calculator — pro-rated move-in days, spouse credit, 2027 ₩14m cap",
                       "zh": "韩国月租税额扣除计算器 — 迁入日按分·周末夫妻配偶·2027年1,400万韩元上限",
                       "ja": "韓国 家賃税額控除計算機 — 転入日按分・週末夫婦の配偶者・2027年1,400万ウォン上限"},
             "desc": {"ko": "총급여 8,000만 원(종합소득금액 7,000만 원) 이하 무주택 세대주·세대원·배우자의 월세 세액공제를 계산합니다. 공제율 15%·17%, 2026년 한도 1,000만 원, 전입신고일·계약기간으로 임차일수 일할, 2027년 지급분 개정안(1,400만 원·청년 17%) 비교까지 한 화면에 담았습니다.",
                      "en": "Calculates the monthly rent tax credit for a home-owning-free household head, member or spouse with gross salary up to ₩80m: 15% or 17%, the ₩10m cap for 2026, pro-rating by move-in date and lease period, and the 2027 amendment (₩14m cap, 17% for young workers).",
                      "zh": "计算总年薪8,000万韩元（综合所得7,000万韩元）以下无房户主·家庭成员·配偶的月租税额扣除。15%·17%扣除率、2026年上限1,000万韩元、按迁入日和合同期间折算租住天数，并比较2027年支付部分修订案（1,400万韩元·青年17%）。",
                      "ja": "総給与8,000万ウォン（総合所得7,000万ウォン）以下の無住宅世帯主・世帯員・配偶者の家賃税額控除を計算します。控除率15%・17%、2026年上限1,000万ウォン、転入日・契約期間による入居日数の按分、2027年支給分の改正案（1,400万ウォン・青年17%）の比較までを一画面にまとめました。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "health-continuation.html", "tool": True,
             "title": {"ko": "건강보험 임의계속가입 보험료 계산기 — 퇴직 후 36개월·50% 경감·지역보험료 비교",
                       "en": "Korea health insurance voluntary continuation calculator — 36 months after leaving a job, 50% reduction",
                       "zh": "韩国健康保险自愿继续参保计算器 — 退休后36个月·50%减免·地区保险费比较",
                       "ja": "韓国 健康保険 任意継続加入 保険料計算機 — 退職後36か月・50%軽減・地域保険料比較"},
             "desc": {"ko": "퇴직 전 최근 12개월 평균 보수월액으로 50% 경감된 월 보험료(건강보험료+장기요양보험료)를 계산하고, 2026년 7.19%·0.9448%와 2027년 0.9994% 요율, 신청 마감일(첫 지역보험료 납부기한+2개월), 최대 36개월 유지 종료일, 보수 외 소득월액보험료, 지역보험료와의 차이를 보여 줍니다.",
                      "en": "From the average monthly remuneration of the last 12 months before retirement, it works out the 50%-reduced monthly premium (health + long-term care), with the 2026 rates (7.19%, 0.9448%) and the 2027 long-term care rate (0.9994%), the application deadline (first regional bill due date + 2 months), the 36-month end date, the non-wage income premium and the difference from the regional premium.",
                      "zh": "以退休前最近12个月的平均月薪酬计算50%减免后的月保险费（健康+长期护理），并反映2026年7.19%·0.9448%与2027年0.9994%费率、申请截止日（第一张地区保险费缴纳期限+2个月）、最长36个月期满日、薪酬外收入月额保险费以及与地区保险费的差额。",
                      "ja": "退職前の直近12か月の平均報酬月額から50%軽減後の月額保険料（健康保険料＋介護保険料）を計算し、2026年の7.19%・0.9448%、2027年の0.9994%の料率、申請期限（初回の地域保険料の納期限＋2か月）、最長36か月の終了日、報酬外所得月額保険料、地域保険料との差額を示します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "medical-credit.html", "tool": True, "ko_only": True,
             "title": {"ko": "의료비 세액공제 계산기 — 실손보험금 차감·총급여 3% 문턱·700만 한도",
                       "en": "Korea medical expense tax credit calculator — insurance deduction, 3% threshold, ₩7m cap",
                       "zh": "韩国医疗费税额抵扣计算器 — 实损保险扣除·总收入3%门槛·700万韩元上限",
                       "ja": "韓国 医療費の税額控除計算機 — 実損保険金の差引・総給与3%の敷居・700万ウォン上限"},
             "desc": {"ko": "실손보험금·본인부담상한제 환급금을 빼고 총급여 3%를 넘는 금액에 15%(미숙아 20%·난임 30%)를 적용합니다. 일반 부양가족 700만 원 한도, 안경 1명당 50만 원, 산후조리원 출산 1회당 200만 원까지 반영합니다.",
                      "en": "Deducts indemnity insurance payouts, applies 15% (20% for premature infants, 30% for fertility treatment) above 3% of gross salary, with the ₩7m cap for general dependents, ₩500k per person for glasses and ₩2m per birth for postpartum care.",
                      "zh": "扣除实损保险金与本人负担上限制退款，对超过总收入3%的金额适用15%（早产儿20%·不孕治疗30%），并反映一般被抚养人700万韩元上限、每人50万韩元眼镜、每次生育200万韩元产后调理院。",
                      "ja": "実損保険金を差し引いたうえで総給与の3%を超える金額に15%（未熟児20%・不妊治療30%）を適用し、一般扶養家族700万ウォン上限、眼鏡1人50万ウォン、産後調理院1回200万ウォンまで反映します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "mortgage-interest.html", "tool": True, "ko_only": True,
             "title": {"ko": "장기주택저당차입금 이자상환액 소득공제 계산기 — 주담대 이자 2,000만 원·2027 실거주 요건 3년 유예",
                       "en": "Korea mortgage interest deduction calculator — ₩20m cap, 3-year transitional rule for the 2027 residence requirement",
                       "zh": "韩国住宅担保贷款利息所得扣除计算器 — 2,000万韩元上限·2027年实际居住要件3年过渡",
                       "ja": "韓国 住宅ローン利子所得控除計算機 — 2,000万ウォン上限・2027年居住要件の3年経過措置"},
             "desc": {"ko": "상환기간 15년 이상·고정금리·비거치식 분할상환 조합으로 연 600만~2,000만 원 한도를 판정합니다. 12월 31일 기준 무주택·1주택 세대주, 취득 당시 기준시가 6억 원 이하(차입 시기별 5억·4억·3억), 등기일부터 3개월 이내 차입, 청약·전세대출 공제와의 합산 한도, 한계세율 절세액, 2027년 실거주 요건의 3년 유예까지 계산합니다.",
                      "en": "Judges the ₩6m–₩20m annual cap from the repayment term, fixed-rate and non-deferred amortisation conditions, checks the household-home-count, acquisition base value (₩600m from 2024 loans) and 3-month borrowing rules, nets the housing-savings and rent-loan deductions, and estimates the tax saving and the 3-year transitional rule for the 2027 actual-residence requirement.",
                      "zh": "根据还款期限15年以上、固定利率、非递延分期偿还条件判定年600万~2,000万韩元上限，审查12月31日无房·1房户主、取得时基准价6亿韩元以下（按借款时期5亿·4亿·3亿）、登记日起3个月内借款、与申购·租房贷款扣除的合计限额、边际税率节税额及2027年实际居住要件的3年过渡。",
                      "ja": "返済期間15年以上・固定金利・据置なし分割返済の組み合わせで年600万〜2,000万ウォンの限度を判定します。12月31日基準の無住宅・1住宅世帯主、取得時基準価格6億ウォン以下（借入時期別5億・4億・3億）、登記日から3か月以内の借入、住宅貯蓄・家賃ローン控除との合算限度、限界税率の節税額、2027年の実居住要件の3年経過措置まで計算します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "cheongyak-score.html", "tool": True, "ko_only": True,
             "title": {"ko": "주택청약 가점 계산기 — 무주택기간 32·부양가족 35·청약통장 17점, 84점 만점",
                       "en": "Korea housing subscription score calculator — 84-point score from no-home period, dependants and savings account",
                       "zh": "韩国住宅申购加分计算器 — 无房期间32分·抚养家属35分·申购存折17分，满分84分",
                       "ja": "韓国 住宅申込加算点計算機 — 無住宅期間32点・扶養家族35点・申込通帳17点、満点84点"},
             "desc": {"ko": "민영주택 일반공급 청약 가점(84점 만점)을 계산합니다. 무주택기간 32점(만 30세·혼인신고일·처분일 중 늦은 날 기산, 소형·저가주택 예외), 부양가족 수 35점(2026.11.24부터 같은 등본+같이 거주), 청약통장 17점(미성년 5년 절사·배우자 50% 최대 3점, 합산 17점)과 1주택 세대·최근 2년 당첨 세대의 가점제 제외를 판정합니다.",
                      "en": "Calculates the 84-point general-supply subscription score: no-home period (32 points, from age 30/marriage/home sale, small cheap-home exception), dependants (35 points, same register plus co-residence from 24 Nov 2026), and savings-account period (17 points, minor period capped at 5 years, spouse 50% up to 3 points), and flags households excluded from the points system.",
                      "zh": "计算民营住宅一般供应的申购加分（满分84分）：无房期间32分（30岁·结婚登记日·处置日中较晚者起算，小面积低价房例外）、抚养家属35分（2026年11月24日起同一户籍并共同居住）、申购存折17分（未成年期间只算5年·配偶50%最多3分，合计上限17分），并判定1套住房家庭与近2年加分制中签家庭是否被排除。",
                      "ja": "民営住宅の一般供給における申込加算点（84点満点）を計算します。無住宅期間32点（30歳・婚姻届出日・処分日のうち遅い日から起算、小型・低価格住宅の例外）、扶養家族35点（2026年11月24日から同一世帯票かつ同居）、申込通帳17点（未成年期間は5年まで・配偶者50%最大3点、合算17点）を判定し、1住宅世帯・直近2年当選世帯の加算制除外も表示します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "insurance-credit.html", "tool": True, "ko_only": True,
             "title": {"ko": "보험료 세액공제 계산기 — 일반 12%·장애인전용 15%, 각 연 100만 원·12월 31일 마감",
                       "en": "Korea insurance premium tax credit calculator — 12% general, 15% disability, ₩1m cap each, 31 Dec deadline",
                       "zh": "韩国保险费税额扣除计算器 — 一般12%·残疾人专用15%，各100万韩元上限·12月31日截止",
                       "ja": "韓国 保険料税額控除計算機 — 一般12%・障害者専用15%、各年間100万ウォン上限・12月31日締切"},
             "desc": {"ko": "2026년 귀속 연말정산 보험료 세액공제를 계산합니다. 일반 보장성보험료(실손·자동차·암·생명보험 등)는 연 100만 원까지 12%, 장애인전용 보장성보험료는 별도 연 100만 원까지 15%를 소득세에서 공제합니다. 한도 초과분, 한도까지 남은 보험료와 추가 절세액, 지방소득세 포함 절감액, 산출세액 한도, 표준세액공제 13만 원 비교, 계약자·피보험자·기본공제대상자 요건과 맞벌이·부모님·태아 사례를 안내합니다.",
                      "en": "Calculates the 2026 Korean year-end insurance premium tax credit: 12% on up to ₩1m of general protection insurance (indemnity, car, cancer, life) and a separate 15% on up to ₩1m of disability-only protection insurance. Shows the over-limit amount, remaining cap and extra saving, local income tax, the tax-liability cap, a comparison with the ₩130,000 standard credit, and the policyholder/insured/dependant rules with common family cases.",
                      "zh": "计算2026年韩国年末结算的保险费税额扣除：一般保障性保险费（实损·汽车·癌症·人寿等）在每年100万韩元以内扣12%，残疾人专用保障性保险费另设100万韩元上限扣15%。并显示超限金额、剩余额度与追加节税额、含地方所得税的节省额、应纳税额上限、与13万韩元标准税额扣除的比较，以及投保人·被保险人·基本扣除对象条件与夫妻双职工·父母·胎儿等案例。",
                      "ja": "2026年分の年末調整における保険料税額控除を計算します。一般の保障性保険料（実損・自動車・がん・生命保険など）は年間100万ウォンまで12%、障害者専用の保障性保険料は別枠で年間100万ウォンまで15%を所得税から控除します。上限超過分、上限までの残額と追加節税額、地方所得税を含む節約額、算出税額の上限、標準税額控除13万ウォンとの比較、契約者・被保険者・基礎控除対象者の要件と共働き・親・胎児などの事例を案内します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "freelance-withholding.html", "tool": True, "ko_only": True,
             "title": {"ko": "프리랜서 원천징수 계산기 2027 — 3.3%→2.2%, 1월 1일 지급분부터",
                       "en": "Korea freelancer withholding tax calculator 2027 — 3.3% to 2.2% for payments from 1 Jan 2027",
                       "zh": "韩国自由职业者预扣税计算器 2027 — 3.3%降至2.2%，2027年1月1日起支付适用",
                       "ja": "韓国 フリーランス源泉徴収計算機 2027 — 3.3%→2.2%、2027年1月1日支払分から"},
             "desc": {"ko": "2027년 1월 1일 이후 지급분부터 프리랜서 인적용역 사업소득 원천징수세율이 3%에서 2%(지방세 포함 3.3%→2.2%)로 낮아집니다. 지급액·지급일·소득 유형별 소득세·지방소득세·원천징수 합계·실수령액과 2026년 대비 차액을 계산하고, 3% 유지 업종(의료보건·보험모집·방문판매·음료품 계약배달), 지급일 기준(부칙 제16조), 원천세 2월 10일·간이지급명세서 2월 말일 기한을 안내합니다.",
                      "en": "Calculates withholding tax on Korean freelancer service income from 1 Jan 2027, when the rate falls from 3% to 2% (3.3% to 2.2% including local income tax): income tax, local tax, net pay and the difference against 2026, plus the trades that stay at 3% and filing deadlines.",
                      "zh": "计算2027年1月1日起支付的韩国自由职业者人工服务所得预扣税：所得税从3%降至2%（含地方税3.3%→2.2%），显示所得税、地方税、预扣合计、实收额及与2026年的差额，并说明维持3%的行业与申报期限。",
                      "ja": "2027年1月1日以降の支払分からフリーランスの人的役務事業所得の源泉徴収税率が3%から2%（地方税込み3.3%→2.2%）に下がる内容を計算します。所得税・地方税・源泉徴収合計・手取り額と2026年比の差額、3%維持の業種と申告期限を案内します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "sme-tax-relief.html", "tool": True, "ko_only": True,
             "title": {"ko": "중소기업 취업자 소득세 감면 계산기 2027 — 권역별 5~10년·연 200만 원",
                       "en": "Korea SME employee income tax relief calculator 2027 — 5–10 years by regional zone, ₩2m annual cap",
                       "zh": "韩国中小企业就业者所得税减免计算器 2027 — 按地区5~10年·每年200万韩元上限",
                       "ja": "韓国 中小企業就業者の所得税減免計算機 2027 — 地域別5〜10年・年200万ウォン上限"},
             "desc": {"ko": "2027년 1월 1일부터 중소기업 취업자 소득세 감면이 근무지 지방우대 권역(1~4권역)별로 달라집니다. 청년 90%·5~10년, 60세 이상·장애인·경력단절 근로자 3년·70~90%, 과세기간별 200만 원 한도. 근무지·취업일·총급여로 감면 종료일, 감면세액, 근로소득세액공제 조정을 반영한 실제 절세액을 계산하고 2026년 귀속 종전 기준·기존 취업자 적용(부칙 제12조)·신청 기한을 안내합니다.",
                      "en": "Calculates the 2027 Korean SME employee income tax relief by workplace zone (zones 1–4): youth 90% for 5–10 years, older/disabled/career-break workers 70–90% for 3 years, ₩2m annual cap, the deduction end date, the adjustment to the earned income tax credit, the 2026 transitional rules and how to claim.",
                      "zh": "计算2027年韩国中小企业就业者所得税减免：按工作地地区（1~4区）青年90%·5~10年，60岁以上·残疾人·职业中断者3年·70~90%，每年200万韩元上限；显示减免结束日、减免税额、劳动所得税额扣除调整后的实际节税额、2026年所属旧标准及申请期限。",
                      "ja": "2027年1月1日からの韓国・中小企業就業者の所得税減免を勤務地の地域優遇ゾーン（1〜4）別に計算します。青年90%・5〜10年、60歳以上・障害者・キャリア中断者3年・70〜90%、年200万ウォン上限。減免終了日、減免税額、勤労所得税額控除の調整を反映した実際の節税額、2026年分の旧基準、既存就業者への適用、申請期限を案内します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "national-pension.html", "tool": True, "ko_only": True,
             "title": {"ko": "국민연금 보험료 계산기 2027 — 1월 1일부터 10%, 근로자 5%·지역가입자 10%",
                       "en": "Korea national pension contribution calculator 2027 — 10% from 1 January, 5% employee / 10% regional",
                       "zh": "韩国国民年金保险费计算器 2027 — 1月1日起10%，劳动者5%·地区加入者10%",
                       "ja": "韓国 国民年金保険料計算機 2027 — 1月1日から10%、労働者5%・地域加入者10%"},
             "desc": {"ko": "2027년 1월 1일부터 국민연금 보험료율이 9.5%에서 10%로 오릅니다. 사업장가입자는 본인·사업주 각 5%, 지역가입자는 전액 10%입니다. 월 소득을 넣으면 기준소득월액(상한 659만 원·하한 41만 원)과 2027년 월 보험료, 2026년(9.5%) 대비 인상액, 연간 본인 부담을 계산하고 2028~2033년 로드맵, 저소득 지역가입자 50% 지원(기준소득월액 100만 원 미만), 청년 생애 첫 연금보험료 지원(1회 41,000원), 출산·군 복무 크레딧 확대와 소득공제를 안내합니다.",
                      "en": "Calculates Korean national pension contributions from 1 January 2027, when the rate rises from 9.5% to 10% (5% each for employee and employer; 10% for regional subscribers): standard monthly income (cap ₩6.59m, floor ₩410k), monthly premium, the increase over 2026 and the annual employee cost, plus the 2028–2033 roadmap, the 50% low-income regional support, the ₩41,000 first-ever youth contribution and the expanded birth/military credits.",
                      "zh": "计算2027年1月1日起韩国国民年金保险费率从9.5%升至10%（职场加入者本人·雇主各5%，地区加入者全额10%）：标准月收入（上限659万韩元·下限41万韩元）、月保险费、较2026年涨幅及年度本人负担，并介绍2028~2033年上调路线、低收入地区加入者50%支持、青年首次保险费41,000韩元、生育·服兵役积分扩大与所得扣除。",
                      "ja": "2027年1月1日から韓国の国民年金保険料率が9.5%から10%に上がる内容を計算します（事業場加入者は本人・事業主各5%、地域加入者は全額10%）。標準所得月額（上限659万ウォン・下限41万ウォン）、月保険料、2026年比の増加額、年間本人負担、2028〜2033年のロードマップ、低所得地域加入者への50%支援、青年の初回保険料41,000ウォン、出産・軍服務クレジット拡大、所得控除を案内します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "first-home-tax.html", "tool": True, "ko_only": True,
             "title": {"ko": "생애최초 취득세 감면 계산기 2027 — 40세 미만 300만 원, 주거용 오피스텔까지",
                       "en": "Korea first-home acquisition tax relief calculator 2027 — ₩3m cap under age 40, officetels included",
                       "zh": "韩国首次购房取得税减免计算器 2027 — 40岁以下300万韩元，含住宅用写字楼",
                       "ja": "韓国 初回住宅取得税減免計算機 2027 — 40歳未満300万ウォン、住居用オフィステルも対象"},
             "desc": {"ko": "2027년 1월 1일부터 생애최초 취득세 감면이 40세 미만 300만 원으로 오르고 주거용 오피스텔도 대상에 들어갑니다(지방세특례제한법 제36조의3, 법률 제22178호). 물건 유형·취득가액·전용면적·수도권 여부·취득일 기준 만 나이를 넣으면 취득세율(주택 1~3% 누진·오피스텔 4%), 산출세액, 감면 한도(300만·200만 원), 감면 후 취득세, 지방교육세·농어촌특별세와 2026년 종전 규정 대비 절감액을 계산합니다. 무주택 요건·예외, 잔금일 기준, 60일 신고, 3년 추징까지 안내합니다.",
                      "en": "Calculates Korean first-home acquisition tax relief from 1 January 2027, when the cap rises to ₩3m for buyers under 40 and residential officetels become eligible: acquisition tax rate (1–3% progressive on homes, 4% on officetels), tax before relief, the ₩3m/₩2m cap, tax after relief, local education tax and rural special tax, and the saving versus the 2026 rules, with eligibility exceptions, the balance-date rule, the 60-day filing deadline and the 3-year clawback.",
                      "zh": "计算2027年1月1日起韩国首次购房取得税减免（40岁以下300万韩元，住宅用写字楼纳入对象，地方税特例限制法第36条之3，法律第22178号）：取得税率（住宅1~3%累进、写字楼4%）、应纳税额、减免上限（300万/200万韩元）、减免后取得税、地方教育税与农渔村特别税，以及与2026年旧规相比的节税额，并介绍无房要件与例外、余款日基准、60日申报、3年追缴。",
                      "ja": "2027年1月1日から韓国の初回住宅取得税減免（40歳未満300万ウォン、住居用オフィステルも対象、地方税特例制限法第36条の3、法律第22178号）を計算します。取得税率（住宅1〜3%累進・オフィステル4%）、算出税額、減免上限（300万・200万ウォン）、減免後の取得税、地方教育税・農漁村特別税、2026年の旧規制との差額を表示し、無住宅要件と例外、残金日基準、60日申告、3年追徴も案内します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "customs-duty.html", "tool": True,
             "title": {"ko": "해외직구 관부가세 계산기 — 목록통관 150달러·미국 200달러·합산과세",
                       "en": "Korea direct-purchase customs duty & VAT calculator — $150 list clearance, $200 from the US",
                       "zh": "韩国海淘关税·增值税计算器 — 目录通关150美元·美国200美元·合并课税",
                       "ja": "韓国 海外通販の関税・付加価値税計算機 — リスト通関150ドル・米国200ドル・合算課税"},
             "desc": {"ko": "물품가격 150달러(미국 발송 목록통관 200달러) 면세 기준과 초과 시 총과세가격 과세를 계산하고, 품목별 기본세율(의류·신발 13%, 가방·시계 8%, 스마트폰 0%)과 부가세 10%, 고급 가방·시계·보석의 개별소비세, 목록통관 배제 품목과 합산과세까지 한 화면에서 판정합니다.",
                      "en": "Judges the clearance route and tax on a direct purchase: the $150 exemption (up to $200 for list clearance from the US), taxation of the whole customs value once it is exceeded, base duty rates by item, 10% VAT, excise on luxury bags and watches, the exclusion schedule and combined taxation.",
                      "zh": "判定海淘物品的通关方式与税额：物品价格150美元（美国发送目录通关200美元）免税标准、超过时对全部课税价格征税、品目基本税率（服装·鞋13%、箱包·手表8%、手机0%）与10%增值税、高价箱包与手表的消费税，以及目录通关排除品目与合并课税。",
                      "ja": "物品価格150ドル（米国発送のリスト通関は200ドル）の免税基準と、超過時の課税価格全体への課税、品目別基本税率（衣類・靴13%、バッグ・時計8%、スマホ0%）と10%の付加価値税、高額バッグ・時計の個別消費税、リスト通関の除外品目と合算課税を判定します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "travel-duty.html", "tool": True,
             "title": {"ko": "해외여행 귀국 휴대품 관세 계산기 — 면세한도 800달러", "en": "Korea traveler duty-free and customs calculator",
                       "zh": "韩国入境旅客携带品关税计算器", "ja": "韓国入国・携帯品関税計算機"},
             "desc": {"ko": "800달러 면세한도와 술 2L·400달러, 담배 200개비, 향수 100mL 한도를 판정하고 초과분에 간이세율을 적용해 예상 세액, 자진신고 감면, 미신고 가산세를 계산합니다.",
                      "en": "Checks the USD 800 allowance plus the separate alcohol, tobacco and perfume limits, applies Korea's simplified rates to the excess, and compares self-declaration with being caught undeclared.",
                      "zh": "判定800美元免税额与酒类2L·400美元、香烟200支、香水100mL限额，对应税部分适用简易税率，计算预计税额、主动申报减免与未申报加征。",
                      "ja": "800ドルの免税枠と酒2L・400ドル、たばこ200本、香水100mLの枠を判定し、超過分に簡易税率を適用して予想税額・自己申告の減額・未申告の加算を計算します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "margin-kr.html", "tool": True,
             "title": {"ko": "국내 쇼핑몰 마진·ROAS 손익분기 계산기", "en": "KR marketplace margin & break-even ROAS calculator",
                       "zh": "韩国电商平台利润·保本 ROAS 计算器", "ja": "国内モール粗利・損益分岐ROAS計算機"},
             "desc": {"ko": "판매가·원가·수수료·반품·부가세·광고비를 넣으면 개당 순이익, 손익분기 ROAS, 목표 마진 판매가를 계산하고 스마트스토어·쿠팡·11번가·지마켓을 같은 조건으로 비교합니다.",
                      "en": "Price, cost, commission, returns, VAT and ad spend in; profit per unit, break-even ROAS and the price for a target margin out, with Smart Store, Coupang, 11st and Gmarket compared on the same terms.",
                      "zh": "输入售价、成本、佣金、退货率、增值税与广告费，得出单件净利润、保本 ROAS 与目标利润率对应的售价，并在同一条件下比较智能商店、Coupang、11st 与 Gmarket。",
                      "ja": "販売価格・原価・手数料・返品率・付加価値税・広告費を入れると、1個あたり純利益・損益分岐ROAS・目標粗利を満たす販売価格を計算し、スマートストア・Coupang・11st・Gmarketを同一条件で比較します。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "adsense.html", "tool": True,
             "title": {"ko": "애드센스 수익 계산기·승인 자가진단", "en": "AdSense revenue calculator & approval self-check",
                       "zh": "AdSense 收益计算器·审核自检", "ja": "AdSense 収益計算・承認セルフ診断"},
             "desc": {"ko": "페이지뷰·CTR·CPC로 일·월·연 수익과 목표 역산, 글을 붙여넣으면 100점 만점 승인 진단.",
                      "en": "Daily, monthly and yearly revenue from pageviews, CTR and CPC with a goal work-back, plus a 100-point approval check on a pasted article.",
                      "zh": "按页面浏览量、点击率、单次点击收入计算日/月/年收益与目标反推，粘贴文章即可做百分制审核自检。",
                      "ja": "ページビュー・CTR・CPCから日/月/年の収益と目標逆算、記事を貼れば100点満点の承認診断。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "style.html", "tool": True,
             "title": {"ko": "체형·사진 기반 스타일 추천", "en": "Style & outfit brief",
                       "zh": "穿搭·风格推荐", "ja": "ファッション・スタイル提案"},
             "desc": {"ko": "BMI·체형과 사진 속 피부 톤을 참고해 2026 겨울~초봄 트렌드 코디 3세트·쇼핑 키워드·룩북 PNG까지. 사진은 기기 안에서만 처리.",
                      "en": "BMI and body type plus skin tone read from your photo, turned into three trend-led outfits, shopping keywords and a lookbook PNG. The photo never leaves your device.",
                      "zh": "参考 BMI、体型与照片中的肤色，给出2026冬~初春趋势的三套搭配、购物关键词与造型卡 PNG。照片仅在设备内处理。",
                      "ja": "BMI・体型と写真の肌の色味を参考に、2026冬〜春先のトレンドコーデ3セット、ショッピングキーワード、ルックブックPNGまで。写真は端末内のみで処理。"},
             "tag": {"ko": "무료", "en": "Free", "zh": "免费", "ja": "無料"}},
            {"href": "links.html",
             "title": {"ko": "추천 상품·용품", "en": "Recommended products", "zh": "推荐商品·用品", "ja": "おすすめ商品・用品"},
             "desc": {"ko": "시츄 쫑이월드 링크와 쿠팡 파트너스 추천 상품.",
                      "en": "Siyu Jjong's World links and Coupang Partners picks.",
                      "zh": "诗秋·中吉世界链接与 Coupang Partners 推荐商品。",
                      "ja": "シジュ・チョンイワールドのリンクとCoupang Partnersのおすすめ商品。"},
             "tag": {"ko": "제휴", "en": "Partner", "zh": "合作", "ja": "提携"}},
        ],
    },
    {
        "id": "guide",
        "no": "06",
        "title": {"ko": "안내·사이트맵·문의", "en": "About, sitemap & contact",
                  "zh": "介绍·网站地图·咨询", "ja": "案内・サイトマップ・お問い合わせ"},
        "desc": {"ko": "매체 소개와 편집 원칙, 광고·제휴, 제보 창구, 그리고 검색엔진용 주소 목록.",
                 "en": "Who we are, how we report, how to advertise or send a tip — and the address lists for search engines.",
                 "zh": "媒体介绍与编辑原则、广告·合作、线索渠道，以及面向搜索引擎的地址列表。",
                 "ja": "媒体紹介と編集方針、広告・提携、情報提供の窓口、検索エンジン向けのアドレス一覧。"},
        "items": [
            {"href": "pro.html",
             "title": {"ko": "무료 리포트 구독", "en": "Free report subscription",
                       "zh": "免费报告订阅", "ja": "無料レポート購読"},
             "desc": {"ko": "매주 월요일, 새 마진 표·원자재·환율 시황·새 무료 도구를 이메일 한 통으로. 메신저로도 받을 수 있습니다.",
                      "en": "Every Monday: new margin tables, raw material and FX figures and new free tools in one email. Messenger delivery too.",
                      "zh": "每周一，把新的利润表、原材料与汇率行情、新免费工具整理成一封邮件。也可用即时通讯接收。",
                      "ja": "毎週月曜日、新しいマージン表・原材料・為替の市況・新しい無料ツールを1通のメールに。メッセンジャーでも受け取れます。"},
             "tag": {"ko": "구독", "en": "Subscribe", "zh": "订阅", "ja": "購読"}},
            {"href": "about.html",
             "title": {"ko": "매체 소개·편집 원칙", "en": "About us & editorial policy",
                       "zh": "媒体介绍·编辑原则", "ja": "媒体紹介・編集方針"},
             "desc": {"ko": "무엇을 어떻게 보도하는지, 팩트체크·정정·광고 분리 기준.",
                      "en": "What we cover, our fact-check and correction rules, and how ads are kept apart from reporting.",
                      "zh": "报道什么、如何报道，事实核查·更正·广告分离标准。",
                      "ja": "何をどう報じるか、ファクトチェック・訂正・広告分離の基準。"},
             "tag": {"ko": "매체", "en": "Desk", "zh": "媒体", "ja": "媒体"}},
            {"href": "terms.html",
             "title": {"ko": "이용약관", "en": "Terms of Service", "zh": "使用条款", "ja": "利用規約"},
             "desc": {"ko": "스토어 거래 조건과 기사·무료 도구의 이용 조건, 정정·분쟁 절차.", "en": "Store terms, conditions for using articles and free tools, and correction and dispute procedures.", "zh": "商店交易条件与报道·免费工具的使用条件，以及更正·争议处理程序。", "ja": "ストアの取引条件と記事・無料ツールの利用条件、訂正・紛争の手続き。"},
             "tag": {"ko": "약관", "en": "Terms", "zh": "条款", "ja": "規約"}},
            {"href": "ad.html",
             "title": {"ko": "광고·스폰서 단가", "en": "Advertise & partner", "zh": "广告·赞助价目", "ja": "広告・スポンサー料金"},
             "desc": {"ko": "배너·스폰서드 리포트·B2B 원가 분석 의뢰와 단가표.",
                      "en": "Banners, sponsored reports and B2B sourcing or cost analysis, with a rate card.",
                      "zh": "横幅、赞助报道、B2B 采购·成本分析委托及价目表。",
                      "ja": "バナー、スポンサードレポート、B2B調達・原価分析の依頼と料金表。"},
             "tag": {"ko": "제휴", "en": "Partner", "zh": "合作", "ja": "提携"}},
            {"href": "contact.html",
             "title": {"ko": "제보·문의", "en": "Tips & contact", "zh": "爆料·咨询", "ja": "情報提供・お問い合わせ"},
             "desc": {"ko": "제보, 정정 요청, 광고 문의를 한 창구에서 접수합니다.",
                      "en": "Send a tip, request a correction or ask about advertising in one place.",
                      "zh": "提供线索、要求更正、咨询广告，统一受理。",
                      "ja": "情報提供、訂正依頼、広告の問い合わせを一つの窓口で。"},
             "tag": {"ko": "문의", "en": "Contact", "zh": "咨询", "ja": "連絡"}},
            {"href": "experts.html",
             "title": {"ko": "전문가 매칭", "en": "Expert matching", "zh": "专家匹配", "ja": "専門家マッチング"},
             "desc": {"ko": "물류·세무·노무·정책자금 등 11개 분야 무료 비교견적.",
                      "en": "Free quotes from 11 fields: logistics, tax, labour, policy loans and more.",
                      "zh": "物流、税务、劳务、政策资金等11个领域免费比较报价。",
                      "ja": "物流・税務・労務・政策資金など11分野の無料比較見積。"},
             "tag": {"ko": "11개 분야", "en": "11 fields", "zh": "11个领域", "ja": "11分野"}},
            {"href": "feed.xml",
             "title": {"ko": "RSS 피드", "en": "RSS feed", "zh": "RSS 订阅", "ja": "RSS フィード"},
             "desc": {"ko": "새 기사를 리더기로 받아 봅니다.",
                      "en": "Follow new stories in your reader.",
                      "zh": "在阅读器中订阅新报道。",
                      "ja": "リーダーで新着記事を購読。"},
             "tag": {"ko": "구독", "en": "Follow", "zh": "订阅", "ja": "購読"}},
            {"href": "sitemap.xml",
             "title": {"ko": "XML 사이트맵", "en": "XML sitemap", "zh": "XML 网站地图", "ja": "XML サイトマップ"},
             "desc": {"ko": "검색엔진용 전체 주소 목록(4개국어).",
                      "en": "Every URL for search engines, in four languages.",
                      "zh": "面向搜索引擎的全部地址（四种语言）。",
                      "ja": "検索エンジン向けの全URL（4言語）。"},
             "tag": {"ko": "검색", "en": "SEO", "zh": "搜索", "ja": "検索"}},
        ],
    },
]

JUMP = {
    "ko": ["뉴스·리포트", "무역·조달·시황", "세무·법률·툴", "크리에이터·라이프", "안내·연락", "최신 기사"],
    "en": ["News", "Trade & procurement", "Tax, law & tools", "Creator & life", "About & contact", "Latest stories"],
    "zh": ["新闻·报告", "贸易·采购·行情", "税务·法律·工具", "创作者·生活", "介绍·联系", "最新报道"],
    "ja": ["ニュース", "貿易・調達・市況", "税務・法律・ツール", "クリエイター・生活", "案内・連絡", "最新記事"],
}


# --- 데이터 읽기 ------------------------------------------------------------
def load_json(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return default


def articles_for(lang):
    name = "articles.json" if lang == "ko" else f"articles.{lang}.json"
    items = load_json(os.path.join(DATA, name), []) or []
    # 그 언어로 발행된 기사만 링크합니다(다른 언어 전용 기사의 404 방지).
    items = [a for a in items if lang in article_locales(a)]
    items = sorted(items, key=lambda a: a.get("publishedAt") or "", reverse=True)
    return items[:LATEST_COUNT]


def category_labels(lang):
    name = "site.json" if lang == "ko" else f"site.{lang}.json"
    site = load_json(os.path.join(DATA, name), {}) or {}
    return {c.get("id"): c.get("label") for c in (site.get("categories") or [])}


def date_label(iso, lang):
    try:
        d = datetime.date.fromisoformat((iso or "")[:10])
    except ValueError:
        return ""
    if lang == "ko":
        return d.strftime("%Y.%m.%d")
    if lang == "en":
        return d.strftime("%b %-d, %Y") if os.name != "nt" else d.strftime("%b %d, %Y")
    return f"{d.year}年{d.month}月{d.day}日"


# --- 조각 -------------------------------------------------------------------
def today_label(lang):
    d = datetime.date.today()
    if lang == "ko":
        return f"{d.year}년 {d.month}월 {d.day}일 " + "월화수목금토일"[d.weekday()] + "요일"
    if lang == "en":
        return d.strftime("%B %-d, %Y") if os.name != "nt" else d.strftime("%B %d, %Y")
    return f"{d.year}年{d.month}月{d.day}日"


def switch_block(lang):
    out = ['<div class="lang-switch" role="group" aria-label="Language">']
    for other in LANGS:
        if other == lang:
            href = PAGE
        elif lang == "ko":
            href = f"{other}/{PAGE}"
        elif other == "ko":
            href = f"../{PAGE}"
        else:
            href = f"../{other}/{PAGE}"
        on = ' class="is-on" aria-current="true"' if other == lang else ""
        out.append(f'<a href="{href}" hreflang="{SWITCH_LANG[other]}" lang="{SWITCH_LANG[other]}"{on}>'
                   f'{SWITCH[other]}</a>')
    out.append("</div>")
    return "".join(out)


def head_block(lang):
    d = TEXT[lang]
    dir_ = DIRS[lang]
    asset = "" if lang == "ko" else "../"
    canon = f"{BASE}/{dir_ + '/' if dir_ else ''}{PAGE}"
    alts = []
    for other in LANGS:
        od = DIRS[other]
        alts.append(f'<link rel="alternate" hreflang="{SWITCH_LANG[other]}" '
                    f'href="{BASE}/{od + "/" if od else ""}{PAGE}">')
    alts.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}/{PAGE}">')
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-adsense-account" content="ca-pub-7853253075143438">
<title>{e(d['title'])}</title>
<meta name="description" content="{e(d['desc'])}">
<meta name="theme-color" content="#17140f">
<link rel="canonical" href="{canon}">
{os.linesep.join(alts)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="INSIGHT BRIEF">
<meta property="og:title" content="{e(d['title'])}">
<meta property="og:description" content="{e(d['desc'])}">
<meta property="og:image" content="{BASE}/assets/img/og.png">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}/assets/img/og.png">
<link rel="icon" href="{asset}assets/img/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="INSIGHT BRIEF RSS" href="feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600;700;900&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{asset}assets/css/style.css?v=20261213a">
<link rel="stylesheet" href="{asset}assets/css/monetize.css?v=20261123m">
<link rel="stylesheet" href="{asset}assets/css/nav.css?v={NAV_CSS_VER}">
<link rel="stylesheet" href="{asset}assets/css/sitemap.css?v={CSS_VER}">
<link rel="stylesheet" href="{asset}assets/css/i18n.css?v={I18N_VER}">"""


def header_block(lang):
    d = TEXT[lang]
    asset = "" if lang == "ko" else "../"
    nav = nav_spec.render(lang, "", ("guide", "sitemap"))
    return f"""<a class="skip" href="#main">{e(d['skip'])}</a>

<header class="site-header">
  <div class="topbar">
    <div class="container">
      <div class="tb-left">
        <span class="live"><i></i>INDEPENDENT</span>
        <span class="tb-sep"></span>
        <span id="today-date">{e(today_label(lang))}</span>
      </div>
      <div class="tb-right">{switch_block(lang)}
        <span class="opt" data-site="brand.tagline">{e(d['tagline'])}</span>
        <span class="tb-sep opt"></span>
        <span data-site="brand.issue">VOL. 01</span>
      </div>
    </div>
  </div>
  <div class="masthead">
    <div class="container">
      <div class="brand">
        <a href="./" aria-label="{e(d['homeAria'])}">
          <span class="mark" aria-hidden="true"></span>
          <span class="name" data-brand-name>INSIGHT <em>BRIEF</em></span>
        </a>
        <div class="sub">
          <b data-site="brand.nameKo">{e(d['brandKo'])}</b>
          <span class="bar" aria-hidden="true"></span>
          <span data-site="brand.slogan">{e(d['slogan'])}</span>
        </div>
      </div>
      <div class="mast-tools">
        <a class="btn btn-ghost btn-sm" href="./">{e(d['home'])}</a>
        <a class="btn btn-accent btn-sm" href="contact.html#tip">{e(d['tip'])}</a>
        <button class="icon-btn search-toggle" type="button" aria-label="{e(d['searchOpen'])}" aria-expanded="false" aria-controls="search-mobile">
          <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="1.7"></circle><path d="m20 20-3.6-3.6" fill="none" stroke="currentColor" stroke-width="1.7"></path></svg>
        </button>
      </div>
    </div>
  </div>
</header>

<div class="nav-wrap">
  <div class="container">
    {nav}
    <form class="search search-desktop" data-search role="search">
      <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="1.7"></circle><path d="m20 20-3.6-3.6" fill="none" stroke="currentColor" stroke-width="1.7"></path></svg>
      <input type="search" name="q" placeholder="{e(d['search'])}" aria-label="{e(d['searchAria'])}" autocomplete="off">
    </form>
  </div>
</div>
<div class="search-mobile" id="search-mobile" hidden>
  <form class="search" data-search role="search">
    <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="1.7"></circle><path d="m20 20-3.6-3.6" fill="none" stroke="currentColor" stroke-width="1.7"></path></svg>
    <input type="search" name="q" placeholder="{e(d['search'])}" aria-label="{e(d['searchAria'])}" autocomplete="off">
  </form>
</div>"""


def section_block(lang, sec):
    no, sid = sec["no"], sec["id"]
    out = [f'<section class="sm-block" id="{sid}" aria-labelledby="sm-{sid}">',
           '  <div class="sm-head">',
           f'    <span class="sm-no">{no}</span>',
           '    <div>',
           f'      <h2 id="sm-{sid}">{e(sec["title"][lang])}</h2>',
           f'      <p>{e(sec["desc"][lang])}</p>',
           '    </div>',
           '  </div>',
           '  <div class="sm-grid">']
    for it in sec["items"]:
        if it.get("ko_only") and lang != "ko":
            # 한국어판만 배포한 도구 — 다른 언어판에는 아직 페이지가 없어 링크하지 않습니다.
            continue
        if it.get("bundle"):
            # 한 묶음 카드 — 제목 + 서식별 바로가기(PI·CI·PL)를 한 칸에 모아 보여 줍니다.
            out.append('    <div class="sm-bundle" role="group" aria-label="%s">' % e(it["title"][lang]))
            out.append(f'      <div class="sm-bundle-main">')
            out.append(f'        <span class="sm-tag">{e(it["tag"][lang])}</span>')
            out.append(f'        <b>{e(it["title"][lang])}</b>')
            out.append(f'        <span class="sm-desc">{e(it["desc"][lang])}</span>')
            out.append('      </div>')
            out.append('      <div class="sm-bundle-links">')
            for lk in it.get("links") or []:
                out.append('        <a href="%s"><span>%s</span><b>%s</b><i>%s</i></a>'
                           % (lk["href"], e(lk["code"]), e(lk["label"][lang]), e(lk["en"])))
            out.append('      </div>')
            out.append('    </div>')
            continue
        cls = "sm-item is-tool" if it.get("tool") else "sm-item"
        out.append(f'    <a class="{cls}" href="{it["href"]}">')
        out.append(f'      <span class="sm-tag">{e(it["tag"][lang])}</span>')
        out.append(f'      <b>{e(it["title"][lang])}</b>')
        out.append(f'      <span class="sm-desc">{e(it["desc"][lang])}</span>')
        out.append(f'      <i>{e(it["href"])}</i>')
        out.append('    </a>')
    out.append('  </div>')
    return "\n".join(out)


def latest_block(lang):
    d = TEXT[lang]
    cats = category_labels(lang)
    rows = []
    for a in articles_for(lang):
        cat = cats.get(a.get("category")) or a.get("category") or ""
        rows.append(
            '<li><a href="a/{id}.html">'
            '<span class="cat">{cat}</span>'
            '<span class="ttl">{ttl}</span>'
            '<span class="dt">{dt}</span>'
            '</a></li>'.format(id=e(a.get("id", "")), cat=e(cat),
                               ttl=e(a.get("title", "")), dt=e(date_label(a.get("publishedAt"), lang))))
    return "\n".join([
        '<section class="sm-block" id="latest" aria-labelledby="sm-latest">',
        '  <div class="sm-head">',
        '    <span class="sm-no">%02d</span>' % (len(SECTIONS) + 1),
        '    <div>',
        f'      <h2 id="sm-latest">{e(d["latest_h2"])}</h2>',
        f'      <p>{e(d["latest_desc"])}</p>',
        '    </div>',
        '  </div>',
        '  <ol class="sm-latest">',
        "\n".join(rows),
        '  </ol>',
        f'  <a class="sm-more" href="a/">{e(d["latest_more"])} →</a>',
        f'  <p class="sm-note">{d["xml_note"]}</p>',
        '</section>',
    ])


def langs_block(lang):
    d = TEXT[lang]
    chips = []
    for other in LANGS:
        if other == lang:
            href = PAGE
        elif lang == "ko":
            href = f"{other}/{PAGE}"
        elif other == "ko":
            href = f"../{PAGE}"
        else:
            href = f"../{other}/{PAGE}"
        on = ' class="is-on"' if other == lang else ""
        chips.append(f'    <a href="{href}" hreflang="{SWITCH_LANG[other]}"{on}>{SWITCH[other]}</a>')
    return "\n".join([
        '<section class="sm-block" id="languages" aria-labelledby="sm-langs">',
        '  <div class="sm-head">',
        '    <span class="sm-no">%02d</span>' % (len(SECTIONS) + 2),
        '    <div>',
        f'      <h2 id="sm-langs">{e(d["lang_h2"])}</h2>',
        f'      <p>{e(d["lang_desc"])}</p>',
        '    </div>',
        '  </div>',
        '  <div class="sm-langs">',
        "\n".join(chips),
        '  </div>',
        '</section>',
    ])


def render(lang):
    d = TEXT[lang]
    asset = "" if lang == "ko" else "../"
    jumps = "\n".join(
        f'      <a href="#{sid}"><b>{i + 1:02d}</b>{e(label)}</a>'
        for i, (sid, label) in enumerate(zip(["news", "trade", "life", "creator", "guide", "latest"], JUMP[lang]))
    )
    i18n_scripts = ""
    if lang != "ko":
        i18n_scripts = (f'\n<script src="data/i18n.fallback.js?v={I18N_VER}"></script>'
                        f'\n<script src="{asset}assets/js/i18n.js?v={I18N_VER}"></script>')
    sections = "\n\n".join(section_block(lang, sec) for sec in SECTIONS)
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
{head_block(lang)}
<!-- IB:VENDORS -->
<script src="https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js" defer></script>
<script src="{asset}assets/js/vendors.js?v=20261124c" defer></script>
<link rel="stylesheet" href="{asset}assets/css/widgets.css?v=20261124c">
<link rel="stylesheet" href="{asset}assets/css/chat.css?v=20261217c">
<!-- /IB:VENDORS -->
</head>
<body data-page="sitemap">
{header_block(lang)}

<main id="main">
  <section class="page-hero">
    <div class="container">
      <div class="inner">
        <span class="kicker">{e(d['kicker'])}</span>
        <h1>{e(d['h1'])}</h1>
        <p>{e(d['lead'])}</p>
        <nav class="sm-jump" aria-label="{e(d['jump'])}">
{jumps}
        </nav>
        <p style="font-size:12px;color:var(--muted)">{e(d['title_note'])}</p>
      </div>
    </div>
  </section>

  <div class="container sm-shell">
{sections}

{latest_block(lang)}

{langs_block(lang)}
  </div>
</main>

<footer class="site-footer" id="site-footer"></footer>

<script src="data/site.fallback.js"></script>
<script src="data/articles.fallback.js"></script>
<script src="{asset}assets/js/monetize.js?v=20261123c"></script>
<script src="{asset}assets/js/nav.js?v={NAV_JS_VER}"></script>{i18n_scripts}
<script src="{asset}assets/js/app.js?v=20261207a"></script>
<!-- IB:CHAT-FLOAT -->
<script src="{asset}assets/js/chat-float.js?v=20261217c" defer></script>
<!-- /IB:CHAT-FLOAT -->
</body>
</html>
"""


def build(langs=None):
    langs = langs or LANGS
    written = []
    for lang in langs:
        dir_ = DIRS[lang]
        folder = os.path.join(ROOT, dir_) if dir_ else ROOT
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, PAGE)
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(lang))
        written.append(os.path.relpath(path, ROOT).replace(os.sep, "/"))
    return written


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", action="append", choices=LANGS)
    args = ap.parse_args()
    files = build(args.lang)
    print("사이트맵 페이지 생성: " + " · ".join(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
