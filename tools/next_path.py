#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""기사 본문 끝 — '이 기사 다음에 쓸 것' (무료 도구 2개 + 브리프 스토어 1개).

2026-12-09 GA4 분석(지난 28일)에서 기사·아카이브 514뷰가 실제로 읽히는 반면
브리프 스토어(store.html)는 16뷰에 그쳤습니다. 기사에서 바로 이어지는 동선이
없었기 때문입니다. 이 모듈은 기사 카테고리에 맞는 무료 도구 두 개와
스토어 상품 하나를 골라 한 블록으로 그립니다.

  · 문안·연결은 이 파일 한 곳에서 4개국어로 만듭니다.
  · tools/seo_static.py 가 기사 정적 본문(article-foot 뒤)에 넣고,
    JS 가 켜지면 assets/js/app.js 가 그 블록을 그대로 옮겨 씁니다.
  · 개인정보(실명·회사명·주소)는 넣지 않습니다. 판매자 표기는 '브리프 스토어'.
"""

import html as _html

MARK = "<!-- IB:NEXT-PATH -->"
END = "<!-- /IB:NEXT-PATH -->"

UI = {
    "ko": {
        "kick": "NEXT · 무료 도구 &amp; 스토어",
        "h2": "이 기사 다음에 쓸 것",
        "p": "기사에 쓴 숫자를 같은 기준으로 다시 계산해 보거나, 실무에 그대로 쓰는 자료로 이어집니다.",
        "tag_tool": "무료 도구",
        "tag_store": "유료 자료 · 브리프 스토어",
        "go_tool": "무료로 열기",
        "go_store": "스토어에서 보기",
        "aria": "이 기사와 이어지는 무료 도구와 스토어 자료",
        "gen_title": "전자책·프로그램·음원 20종",
        "gen_lead": "가이드·워크북·설치형 프로그램·음원 라이선스. 결제와 전달은 크몽에서 합니다.",
        "gen_price": "크몽에서 판매 중",
    },
    "en": {
        "kick": "NEXT · FREE TOOLS &amp; STORE",
        "h2": "What to use after this story",
        "p": "Re-run the numbers in this piece with the same method, or take the working files for the job itself.",
        "tag_tool": "Free tool",
        "tag_store": "Paid · BRIEF STORE",
        "go_tool": "Open free",
        "go_store": "See it in the store",
        "aria": "Free tools and store resources for this story",
        "gen_title": "20 guides, programs and music licenses",
        "gen_lead": "Workbooks, installable programs and music licenses. Payment and delivery run through Kmong.",
        "gen_price": "On sale at Kmong",
    },
    "zh": {
        "kick": "NEXT · 免费工具与商店",
        "h2": "这篇之后用得上的",
        "p": "用同样的口径重算文中的数字，或直接取走干活用的资料。",
        "tag_tool": "免费工具",
        "tag_store": "付费资料 · BRIEF STORE",
        "go_tool": "免费打开",
        "go_store": "到商店查看",
        "aria": "与本篇相关的免费工具与商店资料",
        "gen_title": "电子书·程序·音源 20 种",
        "gen_lead": "指南、工作簿、安装型程序与音源授权。付款与交付在 Kmong 完成。",
        "gen_price": "在 Kmong 销售",
    },
    "ja": {
        "kick": "NEXT · 無料ツールとストア",
        "h2": "この記事のあとに使うもの",
        "p": "記事の数字を同じ基準で計算し直すか、実務でそのまま使う資料へ。",
        "tag_tool": "無料ツール",
        "tag_store": "有料資料 · BRIEF STORE",
        "go_tool": "無料で開く",
        "go_store": "ストアで見る",
        "aria": "この記事に関連する無料ツールとストア資料",
        "gen_title": "電子書・プログラム・音源 20種",
        "gen_lead": "ガイド、ワークブック、インストール型プログラム、音源ライセンス。決済と受け渡しはKmongで。",
        "gen_price": "Kmongで販売中",
    },
}

TOOLS = {
    "tax": {
        "page": "tax.html",
        "name": {"ko": "세무·결산", "en": "Tax & year-end", "zh": "税务·年终结算", "ja": "税務・決算"},
        "desc": {"ko": "부가세·종합소득세·4대보험을 한 화면에서 점검",
                 "en": "VAT, income tax and payroll taxes in one checklist",
                 "zh": "增值税、所得税与社保一页自查",
                 "ja": "消費税・所得税・社会保険を1ページで確認"},
    },
    "salary": {
        "page": "salary.html",
        "name": {"ko": "급여·최저임금", "en": "Pay & minimum wage", "zh": "工资与最低工资", "ja": "給与・最低賃金"},
        "desc": {"ko": "실수령액·주휴수당·퇴직금을 바로 계산",
                 "en": "Take-home pay, weekly holiday pay and severance",
                 "zh": "实发工资、周休津贴、退职金即时计算",
                 "ja": "手取り・週休手当・退職金をすぐ計算"},
    },
    "market": {
        "page": "market.html",
        "name": {"ko": "원자재 시황판", "en": "Commodity board", "zh": "大宗商品行情", "ja": "商品市況ボード"},
        "desc": {"ko": "유가·환율·비철·석유화학 시세를 한 표에",
                 "en": "Oil, FX, metals and petrochemicals in one table",
                 "zh": "油价、汇率、有色金属、石化价格一表掌握",
                 "ja": "原油・為替・非鉄・石油化学を1つの表で"},
    },
    "freight": {
        "page": "freight.html",
        "name": {"ko": "해상운임·물류비", "en": "Sea freight & landed cost", "zh": "海运费与到岸成本", "ja": "海上運賃・着地コスト"},
        "desc": {"ko": "컨테이너 운임과 도착원가를 한 화면에서 비교",
                 "en": "Container rates and landed cost in one screen",
                 "zh": "集装箱运价与到岸成本一屏对比",
                 "ja": "コンテナ運賃と着地コストを1画面で比較"},
    },
    "resell": {
        "page": "resell.html",
        "name": {"ko": "직구·리셀 마진", "en": "Resale margin", "zh": "代购·转售利润", "ja": "転売・マージン"},
        "desc": {"ko": "매입가·수수료·배송비로 남는지 계산",
                 "en": "Check whether fees and shipping still leave a margin",
                 "zh": "用进价、手续费、运费算出是否还有利润",
                 "ja": "仕入れ値・手数料・送料で利益が残るか計算"},
    },
    "forms": {
        "page": "forms.html",
        "name": {"ko": "무료 서식 138종", "en": "138 free forms", "zh": "138 种免费表单", "ja": "無料書式138種"},
        "desc": {"ko": "계약서·B/L·세금계산서를 쓰고 서명해 PDF로",
                 "en": "Contracts, B/L and invoices — fill, sign, export PDF",
                 "zh": "合同、提单、发票填写后签名导出 PDF",
                 "ja": "契約書・B/L・請求書を作成し署名してPDF保存"},
    },
    "law": {
        "page": "law.html",
        "name": {"ko": "법률·판례 리포트", "en": "Law & case report", "zh": "法律与判例报告", "ja": "法律・判例レポート"},
        "desc": {"ko": "물품대금·임금체불·보증금 분쟁을 4단으로 정리",
                 "en": "Unpaid goods, wages and deposits sorted into four steps",
                 "zh": "货款、欠薪、押金纠纷分四步梳理",
                 "ja": "代金・賃金未払い・保証金トラブルを4段で整理"},
    },
    "biz": {
        "page": "biz.html",
        "name": {"ko": "1인 사업자 툴", "en": "Solo business tools", "zh": "个人经营者工具", "ja": "個人事業者のツール"},
        "desc": {"ko": "수입 원가·관부가세·CBM과 견적서 초안까지",
                 "en": "Import cost, duties, CBM and a quote draft",
                 "zh": "进口成本、关税、CBM 与报价单初稿",
                 "ja": "輸入原価・関税・CBM・見積書の下書きまで"},
    },
    "geo": {
        "page": "geo.html",
        "name": {"ko": "AI 검색 노출 진단", "en": "AI search visibility", "zh": "AI 搜索曝光诊断", "ja": "AI検索露出診断"},
        "desc": {"ko": "AI 답변에 내 사이트가 인용되는지 12항목 점검",
                 "en": "Twelve checks on whether AI answers cite your site",
                 "zh": "12 项自检：AI 回答里是否引用你的网站",
                 "ja": "AI回答に自社サイトが引用されるか12項目で点検"},
    },
    "insurance": {
        "page": "insurance.html",
        "name": {"ko": "실손·자동차보험", "en": "Health & auto insurance", "zh": "实损·车险", "ja": "実損・自動車保険"},
        "desc": {"ko": "보장과 보험료를 같은 표에서 비교",
                 "en": "Coverage and premiums compared in one table",
                 "zh": "保障与保费一表对比",
                 "ja": "保障と保険料を一表で比較"},
    },
    "realestate": {
        "page": "realestate.html",
        "name": {"ko": "부동산·토지", "en": "Property & land", "zh": "房地产与土地", "ja": "不動産・土地"},
        "desc": {"ko": "청약·대출·세금 시나리오를 숫자로 비교",
                 "en": "Subscription, loan and tax scenarios in numbers",
                 "zh": "认购、贷款、税负情形用数字对比",
                 "ja": "申込・融資・税のシナリオを数字で比較"},
    },
    "mfgcost": {
        "page": "mfg-cost.html",
        "name": {"ko": "제조·외주 원가", "en": "Manufacturing cost", "zh": "制造·外包成本", "ja": "製造・外注コスト"},
        "desc": {"ko": "재료비·가공비·불량률로 납품 단가 계산",
                 "en": "Unit price from material, processing and defect rates",
                 "zh": "用材料、加工、不良率算供货单价",
                 "ja": "材料費・加工費・不良率から納入単価を計算"},
    },
    "creator": {
        "page": "creator.html",
        "name": {"ko": "블로그·쇼츠 스튜디오", "en": "Blog & Shorts studio", "zh": "博客·短视频工作台", "ja": "ブログ・ショーツ工房"},
        "desc": {"ko": "제목·대본·썸네일 문구를 한 화면에서",
                 "en": "Titles, scripts and thumbnail copy in one place",
                 "zh": "标题、脚本、封面文案一屏完成",
                 "ja": "タイトル・台本・サムネ文言を1画面で"},
    },
    "music": {
        "page": "music.html",
        "name": {"ko": "AI 음악·BGM", "en": "AI music & BGM", "zh": "AI 音乐·BGM", "ja": "AI音楽・BGM"},
        "desc": {"ko": "곡 길이와 분위기로 배경음악 후보 만들기",
                 "en": "Background music candidates by length and mood",
                 "zh": "按长度与氛围生成背景音乐候选",
                 "ja": "長さと雰囲気からBGM候補を作成"},
    },
}

# 기사 카테고리 → 무료 도구 두 개
CAT_TOOLS = {
    "investigative": ("law", "forms"),
    "economy": ("tax", "salary"),
    "trade": ("freight", "market"),
    "ai": ("geo", "biz"),
    "fire": ("forms", "law"),
    "world": ("market", "freight"),
    "property": ("realestate", "tax"),
    "energy": ("market", "mfgcost"),
    "health": ("insurance", "salary"),
    "culture": ("creator", "music"),
    # 화제·트렌드(2026-12-11) — 커뮤니티 화제를 읽은 뒤 바로 써 볼 수 있는 무료 도구.
    "trends": ("creator", "links"),
}

# 스토어 상품 (tools/store_data.py 의 id·가격과 같게 유지)
STORE = {
    "878129": {
        "price": 19000,
        "title": {"ko": "1688 사입 수입원가·통관 서류 워크북",
                  "en": "1688 sourcing, landed cost and customs paperwork workbook",
                  "zh": "1688 采购进口成本·通关单据工作簿",
                  "ja": "1688仕入れの輸入原価・通関書類ワークブック"},
        "lead": {"ko": "발주 전에 확인할 숫자와 통관 서류 8종을 예제와 함께. 41쪽 + 엑셀.",
                 "en": "The numbers to check before ordering and eight customs documents, with examples. 41 pages plus a spreadsheet.",
                 "zh": "下单前要确认的数字与 8 种通关单据，附例题。41 页 + Excel。",
                 "ja": "発注前に確認する数字と通関書類8種を例題つきで。41ページ＋Excel。"},
    },
    "872798": {
        "price": 19000,
        "title": {"ko": "AI로 유튜브·블로그·쇼츠 파이프라인 세팅 가이드",
                  "en": "AI pipeline setup guide for YouTube, blog and Shorts",
                  "zh": "用 AI 搭建 YouTube·博客·短视频流水线的指南",
                  "ja": "AIでYouTube・ブログ・ショーツのパイプラインを組むガイド"},
        "lead": {"ko": "한 편을 쇼츠·롱폼·블로그로 잇는 5단계. 무료 도구만으로.",
                 "en": "Five steps that turn one piece into Shorts, long form and a blog post, using free tools only.",
                 "zh": "把一条内容接成短视频、长视频与博客的 5 个步骤，只用免费工具。",
                 "ja": "1本をショーツ・長尺・ブログへつなぐ5段階。無料ツールだけで。"},
    },
    "887769": {
        "price": 19000,
        "title": {"ko": "매장·유튜브 BGM 29곡 상업용 라이선스",
                  "en": "Commercial BGM license — 29 tracks for shops and YouTube",
                  "zh": "门店·YouTube BGM 29 首商用授权",
                  "ja": "店舗・YouTube向けBGM29曲の商用ライセンス"},
        "lead": {"ko": "29곡과 이용허락 확인서. 매장·영상에 틀어도 되는지 정리.",
                 "en": "29 tracks and a written clearance, so you know what you may play in a shop or a video.",
                 "zh": "29 首曲子与授权确认书，门店与视频能不能用一清二楚。",
                 "ja": "29曲と利用許諾の確認書。店舗・動画で使える範囲を明示。"},
    },
}

CAT_STORE = {
    "trade": "878129",
    "ai": "872798",
    "culture": "887769",
}

PICKS = {
    "en": {
        "href": "links.html#amz-list",
        "tag": "Picks · affiliate",
        "title": "Amazon picks we actually use",
        "lead": "Desk, travel and dog gear the desk actually runs on. Links carry a small commission and do not change the price.",
        "price": "Affiliate links · price unchanged",
        "go": "See the picks",
    },
    "zh": {
        "href": "links.html",
        "tag": "推荐 · 联盟链接",
        "title": "我们在用的东西",
        "lead": "书桌、出行、宠物用品。链接含联盟分成，价格不变。",
        "price": "联盟链接 · 价格不变",
        "go": "查看推荐",
    },
    "ja": {
        "href": "links.html",
        "tag": "おすすめ · アフィリエイト",
        "title": "実際に使っているもの",
        "lead": "机まわり、旅、ペット用品。リンクには成果報酬が含まれますが価格は変わりません。",
        "price": "アフィリエイトリンク · 価格は変わりません",
        "go": "おすすめを見る",
    },
}

PRICE = {
    "ko": lambda n: "{:,}원 · 크몽".format(n),
    "en": lambda n: "KRW {:,} · Kmong".format(n),
    "zh": lambda n: "{:,}韩元 · Kmong".format(n),
    "ja": lambda n: "{:,}ウォン · Kmong".format(n),
}


def _e(s):
    return _html.escape(str(s), quote=True)


def _lang(lang):
    return lang if lang in UI else "ko"


def block(lang="ko", category="", base="../"):
    """기사 하나에 붙일 블록 HTML. lang 은 ko·en·zh·ja, base 는 사이트 루트까지의 상대 경로."""
    lang = _lang(lang)
    t = UI[lang]
    keys = CAT_TOOLS.get(category) or ("market", "tax")
    cards = []
    for k in keys:
        tool = TOOLS.get(k)
        if not tool:
            continue
        cards.append(
            '<a class="ib-next-card" href="{base}{page}">'
            '<span class="ib-next-tag">{tag}</span>'
            '<b>{name}</b>'
            '<span class="ib-next-d">{desc}</span>'
            '<span class="ib-next-go">{go} →</span>'
            "</a>".format(
                base=base, page=tool["page"], tag=_e(t["tag_tool"]),
                name=_e(tool["name"][lang]), desc=_e(tool["desc"][lang]),
                go=_e(t["go_tool"]),
            )
        )
    if lang == "ko":
        pid = CAT_STORE.get(category)
        if pid and pid in STORE:
            p = STORE[pid]
            title, lead = p["title"][lang], p["lead"][lang]
            href = "{base}store.html#p-{pid}".format(base=base, pid=pid)
            price = PRICE[lang](p["price"])
        else:
            title, lead = t["gen_title"], t["gen_lead"]
            href = "{base}store.html#catalog".format(base=base)
            price = t["gen_price"]
        tag, go = t["tag_store"], t["go_store"]
    else:
        # 해외판 store.html 은 한국어 상품이 없고 마켓플레이스도 비어 있습니다.
        # 같은 목적(구매로 이어지는 동선)을 링크 모음으로 잇습니다.
        k = PICKS[lang]
        title, lead, price, href = k["title"], k["lead"], k["price"], base + k["href"]
        tag, go = k["tag"], k["go"]
    cards.append(
        '<a class="ib-next-card ib-next-card--store" href="{href}">'
        '<span class="ib-next-body">'
        '<span class="ib-next-tag">{tag}</span>'
        '<b>{title}</b>'
        '<span class="ib-next-d">{lead}</span>'
        '<span class="ib-next-price">{price}</span>'
        "</span>"
        '<span class="ib-next-go">{go} →</span>'
        "</a>".format(
            href=href, tag=_e(tag), title=_e(title), lead=_e(lead),
            price=_e(price), go=_e(go),
        )
    )
    return (
        MARK + "\n"
        '<section class="ib-next" aria-label="{aria}">'
        '<div class="ib-next-hd">'
        '<span class="ib-next-k">{kick}</span>'
        '<h2 id="ib-next-h">{h2}</h2>'
        '<p>{p}</p>'
        "</div>"
        '<div class="ib-next-grid">{cards}</div>'
        "</section>\n"
        + END
    ).format(
        aria=_e(t["aria"]), kick=t["kick"], h2=_e(t["h2"]), p=_e(t["p"]),
        cards="".join(cards),
    )


if __name__ == "__main__":
    import sys
    lang = sys.argv[1] if len(sys.argv) > 1 else "ko"
    cat = sys.argv[2] if len(sys.argv) > 2 else "trade"
    print(block(lang, cat))
