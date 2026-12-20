#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""제휴 마케팅 고지(Affiliate Disclosure) 4개국어 페이지를 만듭니다.

  python3 tools/build_policy_pages.py

만드는 파일
  /affiliate-disclosure.html       (ko)
  /en/affiliate-disclosure.html
  /zh/affiliate-disclosure.html
  /ja/affiliate-disclosure.html

개인정보처리방침(/privacy.html 등)과 같은 손으로 관리하는 정적 페이지 계열이라
i18n_pages.py 의 자동 번역 대상이 아닙니다. 문구는 이 파일에서 직접 고칩니다.
디자인(인라인 CSS)은 /privacy.html 의 <style> 블록을 그대로 가져다 씁니다.
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BASE = "https://insightbriefnews.com"
EFFECTIVE = {"ko": "2026년 12월 2일", "en": "2 December 2026", "zh": "2026年12月2日", "ja": "2026年12月2日"}

LANGS = {
    "ko": {
        "dir": "", "htmlLang": "ko", "ogLocale": "ko_KR",
        "title": "제휴 마케팅 고지 — INSIGHT BRIEF",
        "desc": "INSIGHT BRIEF의 제휴(어필리에이트) 링크 고지: 어떤 링크가 제휴 링크인지, 수수료가 어떻게 발생하는지, 편집 독립성과 쿠키 거부 방법을 안내합니다.",
        "h1": "제휴 마케팅 고지",
        "nav": [("", "홈"), ("about.html", "소개"), ("privacy.html", "개인정보처리방침"), ("terms.html", "이용약관"),
                ("affiliate-disclosure.html", "제휴 고지"), ("contact.html", "제보·문의"), ("sitemap.html", "사이트맵")],
        "foot": [("", "홈"), ("about.html", "소개 · 편집 원칙"), ("privacy.html", "개인정보처리방침"), ("terms.html", "이용약관"),
                 ("affiliate-disclosure.html", "제휴 마케팅 고지"), ("contact.html", "제보 · 문의"),
                 ("ad.html", "광고 · 협찬"), ("sitemap.html", "사이트맵")],
    },
    "en": {
        "dir": "en/", "htmlLang": "en", "ogLocale": "en_US",
        "title": "Affiliate Disclosure — INSIGHT BRIEF",
        "desc": "How INSIGHT BRIEF uses affiliate links: which links are affiliate links, how we are compensated, our editorial independence, and how to opt out of affiliate cookies.",
        "h1": "Affiliate Disclosure",
        "nav": [("", "Home"), ("about.html", "About"), ("privacy.html", "Privacy"), ("terms.html", "Terms"),
                ("affiliate-disclosure.html", "Affiliate Disclosure"), ("contact.html", "Contact"), ("sitemap.html", "Sitemap")],
        "foot": [("", "Home"), ("about.html", "About & editorial policy"), ("privacy.html", "Privacy Policy"), ("terms.html", "Terms of Service"),
                 ("affiliate-disclosure.html", "Affiliate Disclosure"), ("contact.html", "Contact"),
                 ("ad.html", "Advertise"), ("sitemap.html", "Sitemap")],
    },
    "zh": {
        "dir": "zh/", "htmlLang": "zh-Hans", "ogLocale": "zh_CN",
        "title": "联盟营销披露 — INSIGHT BRIEF",
        "desc": "INSIGHT BRIEF 的联盟营销（推广链接）披露：哪些链接属于推广链接、佣金如何产生、编辑独立性以及如何拒绝推广 Cookie。",
        "h1": "联盟营销披露",
        "nav": [("", "首页"), ("about.html", "关于"), ("privacy.html", "隐私政策"), ("terms.html", "使用条款"),
                ("affiliate-disclosure.html", "联盟营销披露"), ("contact.html", "联系"), ("sitemap.html", "网站地图")],
        "foot": [("", "首页"), ("about.html", "关于 · 编辑原则"), ("privacy.html", "隐私政策"), ("terms.html", "使用条款"),
                 ("affiliate-disclosure.html", "联盟营销披露"), ("contact.html", "联系"),
                 ("ad.html", "广告"), ("sitemap.html", "网站地图")],
    },
    "ja": {
        "dir": "ja/", "htmlLang": "ja", "ogLocale": "ja_JP",
        "title": "アフィリエイト開示 — INSIGHT BRIEF",
        "desc": "INSIGHT BRIEF のアフィリエイトリンクに関する開示：どのリンクがアフィリエイトか、報酬の仕組み、編集の独立性、Cookie の拒否方法を説明します。",
        "h1": "アフィリエイト開示",
        "nav": [("", "ホーム"), ("about.html", "紹介"), ("privacy.html", "プライバシーポリシー"), ("terms.html", "利用規約"),
                ("affiliate-disclosure.html", "アフィリエイト開示"), ("contact.html", "お問い合わせ"), ("sitemap.html", "サイトマップ")],
        "foot": [("", "ホーム"), ("about.html", "紹介・編集方針"), ("privacy.html", "プライバシーポリシー"), ("terms.html", "利用規約"),
                 ("affiliate-disclosure.html", "アフィリエイト開示"), ("contact.html", "お問い合わせ"),
                 ("ad.html", "広告"), ("sitemap.html", "サイトマップ")],
    },
}

C = {}

# ---------------------------------------------------------------- 한국어
C["ko"] = {
    "sub": "시행일 %s · INSIGHT BRIEF(인사이트 브리프, insightbriefnews.com)" % EFFECTIVE["ko"],
    "intro": "인사이트 브리프는 일부 기사·도구·추천 목록에 <strong>제휴(어필리에이트) 링크</strong>를 포함합니다. "
             "이 페이지는 어떤 링크가 제휴 링크인지, 수수료가 어떻게 발생하는지, 그리고 편집이 광고·제휴와 어떻게 분리되어 있는지를 밝힙니다.",
    "blocks": [
        ("h2", "1. 한 줄 요약"),
        ("ul", [
            "일부 링크는 제휴 링크입니다. 그 링크를 통해 상품을 구매하거나 서비스에 가입하면, 독자에게 <strong>추가 비용 없이</strong> 판매처가 저희에게 수수료를 지급할 수 있습니다.",
            "수수료는 기사 선택·논조·순위에 영향을 주지 않습니다. 광고·협찬 콘텐츠는 별도로 ‘광고’ 또는 ‘협찬’으로 표시합니다.",
        ]),
        ("h2", "2. 어떤 링크가 제휴 링크인가"),
        ("ul", [
            "쇼핑·가격 비교·리셀 마진 페이지의 상품 구매 링크 (예: 쿠팡 파트너스 <code>link.coupang.com</code> 링크)",
            "금융·투자·업무 도구와 구독 서비스의 가입·체험 링크 (예: Impact.com, PartnerStack, TradingView 등 제휴 네트워크를 거치는 링크)",
            "제휴 링크가 있는 문단이나 링크 옆에 ‘제휴 링크 포함’ 표기를 붙이고, 페이지 상단에서도 이 고지로 오는 링크를 둡니다.",
            "정부·공공기관·통계·보도자료 등 인용 자료로 가는 링크는 제휴 링크가 아닙니다.",
        ]),
        ("h2", "3. 수수료는 어떻게 발생하나"),
        ("ul", [
            "판매 금액의 일정 비율, 또는 회원가입·체험 신청 1건당 정해진 금액(바운티) 형태로 지급됩니다.",
            "요율과 지급 조건은 제휴 프로그램마다 다르며, 저희가 상품 가격을 정하거나 바꿀 수 없습니다.",
            "수수료가 붙지 않는 링크도 같은 기준으로 소개합니다. 수익이 없다는 이유로 빼지 않습니다.",
        ]),
        ("h2", "4. 독자가 더 내는 돈은 없습니다"),
        ("ul", [
            "제휴 링크를 거쳐도 가격은 판매처의 공개 가격과 같습니다. 제휴 프로그램의 할인 코드가 적용되면 오히려 낮아질 수 있습니다.",
            "최종 가격·배송·교환·환불 조건은 판매처 정책을 따릅니다. 구매 전에 판매처의 약관과 반품 조건을 확인하세요.",
        ]),
        ("h2", "5. 편집 독립성"),
        ("ul", [
            "무엇을 보도할지, 어떤 상품을 비교할지, 순위를 어떻게 매길지는 편집실이 정합니다.",
            "리셀 마진·가격 비교표의 순위는 공개한 계산 기준(원가·관부가세·국내 시세 등)으로 계산하고, 기준과 계산일자를 표에 함께 적습니다. 기준을 바꾸면 그 사실도 표에 남깁니다.",
            "제휴 수수료율, 광고 계약, 협찬 여부는 기사 선택과 논조에 영향을 주지 않습니다. 특정 논조를 조건으로 하는 광고는 받지 않습니다.",
            "협찬·광고 콘텐츠는 제목과 본문 첫머리에 ‘광고’ 또는 ‘협찬’으로 표시하고, 일반 기사와 다른 라벨로 구분합니다.",
        ]),
        ("h2", "6. 하지 않는 것"),
        ("ul", [
            "대가를 받고 긍정적인 평가를 쓰거나, 광고주가 기사 내용을 사전에 검열하는 것",
            "제휴 링크를 일반 링크처럼 숨기거나 표시를 빼는 것",
            "확인하지 않은 가격·재고·할인을 사실인 것처럼 적는 것",
            "근거 없는 긴급성 문구(‘오늘만’, ‘품절 임박’)로 구매를 재촉하는 것",
        ]),
        ("h2", "7. 쿠키·추적과 거부 방법"),
        ("ul", [
            "제휴 네트워크와 판매처는 링크 클릭 시 쿠키를 설정해 어느 사이트에서 유입됐는지, 구매·가입이 이뤄졌는지를 기록합니다. 이 쿠키는 저희 사이트가 아니라 해당 사업자의 정책을 따릅니다.",
            "쿠키 보존 기간은 프로그램마다 다릅니다(통상 1일~90일).",
            "브라우저 설정에서 쿠키를 차단하거나 삭제할 수 있습니다. 이 경우 일부 할인·적립이 적용되지 않을 수 있으나, 기사 열람에는 제한이 없습니다.",
            "맞춤 광고 거부: <a href=\"https://adssettings.google.com\" rel=\"nofollow noopener\" target=\"_blank\">Google 광고 설정</a> · <a href=\"https://www.aboutads.info/choices/\" rel=\"nofollow noopener\" target=\"_blank\">aboutads.info</a> · EU 이용자는 <a href=\"https://www.youronlinechoices.com/\" rel=\"nofollow noopener\" target=\"_blank\">youronlinechoices.com</a>",
            "개인정보 처리 전반은 <a href=\"%sprivacy.html\">개인정보처리방침</a>에 적었습니다." % "/",
        ]),
        ("h2", "8. 광고와의 구분"),
        ("p", "Google AdSense 광고는 제휴 링크와 별개이며, 광고 지면은 기사 본문과 시각적으로 분리되어 있습니다. "
              "광고·협찬 상품과 단가는 <a href=\"/ad.html\">광고 · 협찬 안내</a>에서 확인할 수 있습니다."),
        ("h2", "9. 표시 기준과 법적 근거"),
        ("ul", [
            "<strong>미국</strong> — 연방거래위원회(FTC) 추천·보증 가이드(16 CFR Part 255)에 따라 제휴 관계를 명시합니다.",
            "<strong>EU·영국</strong> — 불공정거래관행지침(UCPD)상 상업적 커뮤니케이션 표시 요건을 따릅니다.",
            "<strong>한국</strong> — 표시·광고의 공정화에 관한 법률상 추천·보증 표시 기준에 따라 경제적 이해관계를 밝힙니다.",
            "이 고지는 법률 자문이 아니며, 각 제휴 프로그램의 최신 약관이 우선합니다.",
        ]),
        ("h2", "10. 문의와 변경"),
        ("ul", [
            "제휴·광고 관련 문의: <a href=\"mailto:contact@insightbriefnews.com\">contact@insightbriefnews.com</a> (제목에 ‘제휴’ 표기)",
            "이 고지가 바뀌면 이 페이지에 시행일과 함께 게시합니다. 중요한 변경은 사이트 상단에 공지합니다.",
        ]),
        ("note", "이 사이트는 인터넷신문 등록 언론사가 아닌 독립 리서치 미디어입니다. 편집 원칙은 <a href=\"/about.html\">소개 · 편집 원칙</a>, "
                 "개인정보 처리는 <a href=\"/privacy.html\">개인정보처리방침</a>에 있습니다. 문의: <a href=\"mailto:contact@insightbriefnews.com\">contact@insightbriefnews.com</a>"),
    ],
}

# ---------------------------------------------------------------- English
C["en"] = {
    "sub": "Effective %s · INSIGHT BRIEF (insightbriefnews.com)" % EFFECTIVE["en"],
    "intro": "INSIGHT BRIEF includes <strong>affiliate links</strong> in some articles, tools and buying guides. "
             "This page explains which links are affiliate links, how we are compensated, and how our editorial work is kept separate from advertising and affiliate income.",
    "blocks": [
        ("h2", "1. In short"),
        ("ul", [
            "Some links are affiliate links. If you buy a product or sign up for a service through one of them, the merchant may pay us a commission <strong>at no extra cost to you</strong>.",
            "Commission never affects what we cover, how we cover it or where a product ranks. Sponsored or paid content is labelled ‘Ad’ or ‘Sponsored’.",
        ]),
        ("h2", "2. Which links are affiliate links"),
        ("ul", [
            "Product links on shopping, price-comparison and resale-margin pages (for example Coupang Partners <code>link.coupang.com</code> links)",
            "Sign-up and trial links for financial, investing and business tools and subscription services (for example links that pass through affiliate networks such as Impact.com, PartnerStack or TradingView)",
            "Where a paragraph contains an affiliate link, we mark it ‘Includes affiliate links’ or ‘Ad’ near the link, and the page links back to this disclosure.",
            "Links to citations and primary sources — government and public bodies, statistics, press releases — are not affiliate links.",
        ]),
        ("h2", "3. How we are compensated"),
        ("ul", [
            "We may receive a percentage of the sale price, or a fixed amount (bounty) for each sign-up or trial.",
            "Rates and payment terms differ by programme. We cannot set or change the price of any product.",
            "We also cover links that earn us nothing, on the same terms. We do not drop a product because it pays no commission.",
        ]),
        ("h2", "4. No extra cost to you"),
        ("ul", [
            "Prices are the same whether you use an affiliate link or not. If a programme offers a discount code, the price may be lower.",
            "Final price, delivery, exchange and refund terms follow the seller's policy. Please check the seller's terms and return policy before you buy.",
        ]),
        ("h2", "5. Editorial independence"),
        ("ul", [
            "The newsroom decides what to report, which products to compare and how to rank them.",
            "Rankings in our resale-margin and price-comparison tables are calculated with the criteria we publish (cost, duties and import VAT, domestic resale price, fees). The table states the criteria and the calculation date, and we note any change to the criteria in the table.",
            "Commission rates, advertising contracts and sponsorships do not affect story selection or tone. We do not accept advertising that is conditional on a particular editorial line.",
            "Sponsored or paid content is labelled ‘Ad’ or ‘Sponsored’ in the title and at the top of the body, and is visually distinct from editorial articles.",
        ]),
        ("h2", "6. What we do not do"),
        ("ul", [
            "Write positive reviews in exchange for payment, or let an advertiser review an article before publication",
            "Hide affiliate links or remove the disclosure",
            "Present prices, stock or discounts we have not checked as fact",
            "Push purchases with unsupported urgency (‘today only’, ‘almost sold out’)",
        ]),
        ("h2", "7. Cookies, tracking and how to opt out"),
        ("ul", [
            "Affiliate networks and merchants set cookies when you click a link, to record which site referred you and whether a purchase or sign-up followed. Those cookies are governed by the operator's policy, not this site's.",
            "Cookie lifetimes differ by programme, typically from 1 to 90 days.",
            "You can block or delete cookies in your browser settings. Some discounts or rewards may then not apply, but you can still read every article.",
            "To opt out of personalised advertising: <a href=\"https://adssettings.google.com\" rel=\"nofollow noopener\" target=\"_blank\">Google Ad Settings</a> · <a href=\"https://www.aboutads.info/choices/\" rel=\"nofollow noopener\" target=\"_blank\">aboutads.info</a> · in the EU, <a href=\"https://www.youronlinechoices.com/\" rel=\"nofollow noopener\" target=\"_blank\">youronlinechoices.com</a>",
            "Our wider handling of personal data is described in the <a href=\"/en/privacy.html\">Privacy Policy</a>.",
        ]),
        ("h2", "8. Keeping advertising separate"),
        ("p", "Google AdSense advertising is separate from affiliate links, and ad placements are visually separated from article text. "
              "Advertising and sponsorship products and rates are listed on the <a href=\"/en/ad.html\">Advertise</a> page."),
        ("h2", "9. Disclosure standards and legal basis"),
        ("ul", [
            "<strong>United States</strong> — we disclose affiliate relationships in line with the Federal Trade Commission's Endorsement Guides (16 CFR Part 255).",
            "<strong>EU and UK</strong> — we follow the commercial-communication disclosure requirements of the Unfair Commercial Practices Directive (UCPD).",
            "<strong>Korea</strong> — we disclose our economic interest under the Act on Fair Labelling and Advertising of Recommendations and Endorsements.",
            "This page is not legal advice. The current terms of each affiliate programme take precedence.",
        ]),
        ("h2", "10. Contact and changes"),
        ("ul", [
            "Affiliate and advertising questions: <a href=\"mailto:contact@insightbriefnews.com\">contact@insightbriefnews.com</a> (please put ‘Affiliate’ in the subject)",
            "If this disclosure changes, we publish the new version on this page with a new effective date. Significant changes are also announced at the top of the site.",
        ]),
        ("note", "This site is an independent research publication, not a registered Korean internet newspaper. Our editorial standards are in <a href=\"/en/about.html\">About · Editorial principles</a>, "
                 "and our data practices in the <a href=\"/en/privacy.html\">Privacy Policy</a>. Contact: <a href=\"mailto:contact@insightbriefnews.com\">contact@insightbriefnews.com</a>"),
    ],
}

# ---------------------------------------------------------------- 中文
C["zh"] = {
    "sub": "生效日期 %s · INSIGHT BRIEF（insightbriefnews.com）" % EFFECTIVE["zh"],
    "intro": "INSIGHT BRIEF 在部分报道、工具和选购指南中包含<strong>联盟营销（推广）链接</strong>。"
             "本页说明哪些链接属于推广链接、佣金如何产生，以及我们的编辑工作如何与广告和推广收入保持分离。",
    "blocks": [
        ("h2", "1. 简要说明"),
        ("ul", [
            "部分链接为推广链接。您通过这些链接购买商品或注册服务时，商家可能向我们支付佣金，<strong>不会增加您的支出</strong>。",
            "佣金不影响我们报道什么、如何报道以及商品排名。赞助或付费内容会单独标注为“广告”或“赞助”。",
        ]),
        ("h2", "2. 哪些链接属于推广链接"),
        ("ul", [
            "购物、比价与转售利润页面中的商品购买链接（例如 Coupang Partners 的 <code>link.coupang.com</code> 链接）",
            "金融、投资、经营工具及订阅服务的注册与试用链接（例如经由 Impact.com、PartnerStack、TradingView 等联盟网络跳转的链接）",
            "含有推广链接的段落或链接旁会标注“包含推广链接”或“广告”，页面顶部也提供返回本披露的链接。",
            "指向政府、公共机构、统计资料、新闻稿等引用来源的链接不属于推广链接。",
        ]),
        ("h2", "3. 佣金如何产生"),
        ("ul", [
            "形式为销售额的一定比例，或每次注册、试用申请对应的固定金额（bounty）。",
            "费率与结算条件因推广计划而异，我们无法决定或改变商品价格。",
            "不产生佣金的链接我们同样按相同标准介绍，不会因为没有收益而删除。",
        ]),
        ("h2", "4. 您无需额外付费"),
        ("ul", [
            "通过推广链接购买时，价格与商家公开价格相同；若适用推广计划的优惠码，价格可能更低。",
            "最终价格、配送、换货与退款条件以商家政策为准。购买前请确认商家的条款与退货政策。",
        ]),
        ("h2", "5. 编辑独立性"),
        ("ul", [
            "报道内容、比较对象与排名方式由编辑部决定。",
            "转售利润与比价表的排名按我们公开的计算标准（成本、关税与进口增值税、国内转售价、手续费等）计算，表中同时列出标准与计算日期；标准变更也会在表中注明。",
            "佣金费率、广告合同与赞助与否不影响选题与报道倾向。我们不接受以特定报道倾向为条件的广告。",
            "赞助与广告内容在标题和正文开头标注“广告”或“赞助”，并以不同的标签与一般报道区分。",
        ]),
        ("h2", "6. 我们不做的事"),
        ("ul", [
            "收取报酬撰写正面评价，或让广告主在发布前审查报道内容",
            "把推广链接伪装成普通链接或省略标注",
            "把未经核实的价格、库存或折扣写成事实",
            "用没有依据的紧迫措辞（“仅限今天”“即将售罄”）催促购买",
        ]),
        ("h2", "7. Cookie、追踪与拒绝方式"),
        ("ul", [
            "联盟网络与商家会在您点击链接时设置 Cookie，用于记录从哪个网站进入以及是否完成购买或注册。这些 Cookie 适用该运营方的政策，而非本站政策。",
            "Cookie 保存期限因计划而异，通常为 1 至 90 天。",
            "您可以在浏览器设置中阻止或删除 Cookie。此时部分优惠或积分可能无法适用，但浏览报道不受限制。",
            "拒绝个性化广告：<a href=\"https://adssettings.google.com\" rel=\"nofollow noopener\" target=\"_blank\">Google 广告设置</a> · <a href=\"https://www.aboutads.info/choices/\" rel=\"nofollow noopener\" target=\"_blank\">aboutads.info</a> · 欧盟用户可使用 <a href=\"https://www.youronlinechoices.com/\" rel=\"nofollow noopener\" target=\"_blank\">youronlinechoices.com</a>",
            "个人信息的整体处理方式见<a href=\"/zh/privacy.html\">隐私政策</a>。",
        ]),
        ("h2", "8. 与广告的区分"),
        ("p", "Google AdSense 广告与推广链接相互独立，广告版位与报道正文在视觉上分离。"
              "广告与赞助产品及价格见<a href=\"/zh/ad.html\">广告</a>页面。"),
        ("h2", "9. 标注标准与法律依据"),
        ("ul", [
            "<strong>美国</strong> — 依据联邦贸易委员会（FTC）代言与推荐指南（16 CFR Part 255）披露推广关系。",
            "<strong>欧盟与英国</strong> — 遵循不公平商业行为指令（UCPD）关于商业信息标示的要求。",
            "<strong>韩国</strong> — 依据《表示广告公正化法》关于推荐与保证的标示标准，公开经济利益关系。",
            "本页不构成法律意见；各推广计划的最新条款优先适用。",
        ]),
        ("h2", "10. 联系与变更"),
        ("ul", [
            "推广与广告咨询：<a href=\"mailto:contact@insightbriefnews.com\">contact@insightbriefnews.com</a>（标题请注明“推广”）",
            "本披露变更时，将在本页公布并注明新的生效日期；重要变更会在网站顶部公告。",
        ]),
        ("note", "本站为独立研究型媒体，并非韩国注册的网络新闻机构。编辑原则见<a href=\"/zh/about.html\">关于 · 编辑原则</a>，"
                 "个人信息处理见<a href=\"/zh/privacy.html\">隐私政策</a>。联系：<a href=\"mailto:contact@insightbriefnews.com\">contact@insightbriefnews.com</a>"),
    ],
}

# ---------------------------------------------------------------- 日本語
C["ja"] = {
    "sub": "施行日 %s · INSIGHT BRIEF（insightbriefnews.com）" % EFFECTIVE["ja"],
    "intro": "INSIGHT BRIEF は、一部の記事・ツール・購入ガイドに<strong>アフィリエイトリンク</strong>を含みます。"
             "本ページでは、どのリンクがアフィリエイトリンクか、報酬がどのように発生するか、編集と広告・アフィリエイト収入をどのように分けているかを説明します。",
    "blocks": [
        ("h2", "1. 要点"),
        ("ul", [
            "一部のリンクはアフィリエイトリンクです。そのリンク経由で商品を購入したりサービスに登録したりすると、販売店から当サイトに報酬が支払われる場合があります。<strong>読者の負担が増えることはありません</strong>。",
            "報酬が、取り上げる記事・論調・順位に影響することはありません。広告・提供（スポンサード）コンテンツは「広告」「提供」と明示します。",
        ]),
        ("h2", "2. アフィリエイトリンクの範囲"),
        ("ul", [
            "ショッピング・価格比較・転売利益のページにある商品購入リンク（例：Coupang Partners の <code>link.coupang.com</code> リンク）",
            "金融・投資・業務ツール、サブスクリプションサービスの登録・体験リンク（例：Impact.com、PartnerStack、TradingView などのアフィリエイトネットワークを経由するリンク）",
            "アフィリエイトリンクを含む段落やリンクの近くに「アフィリエイトリンクを含む」または「広告」と表示し、ページ上部からも本開示へリンクします。",
            "政府・公共機関・統計・報道資料など引用元へのリンクはアフィリエイトリンクではありません。",
        ]),
        ("h2", "3. 報酬の発生方法"),
        ("ul", [
            "販売額の一定割合、または登録・体験申し込み1件ごとの固定額（バウンティ）の形で支払われます。",
            "料率と支払条件はプログラムごとに異なり、当サイトが商品価格を決めたり変更したりすることはできません。",
            "報酬が発生しないリンクも同じ基準で紹介します。収益がないという理由で外すことはしません。",
        ]),
        ("h2", "4. 読者の追加負担はありません"),
        ("ul", [
            "アフィリエイトリンク経由でも価格は販売店の表示価格と同じです。プログラムの割引コードが適用されれば、むしろ安くなる場合があります。",
            "最終価格・配送・交換・返品の条件は販売店のポリシーに従います。購入前に販売店の規約と返品条件をご確認ください。",
        ]),
        ("h2", "5. 編集の独立性"),
        ("ul", [
            "何を報じ、どの商品を比較し、どう順位づけるかは編集部が決めます。",
            "転売利益・価格比較表の順位は、公開している計算基準（原価・関税と輸入VAT・国内相場・手数料など）で算出し、基準と計算日を表に併記します。基準を変更した場合はその事実も表に残します。",
            "アフィリエイト料率、広告契約、提供の有無は、記事の選択や論調に影響しません。特定の論調を条件とする広告は受けません。",
            "提供・広告コンテンツは、タイトルと本文冒頭に「広告」「提供」と表示し、通常の記事と異なるラベルで区別します。",
        ]),
        ("h2", "6. 行わないこと"),
        ("ul", [
            "報酬を受けて肯定的な評価を書くこと、広告主に掲載前の記事内容を確認させること",
            "アフィリエイトリンクを通常のリンクのように隠したり、表示を省いたりすること",
            "確認していない価格・在庫・割引を事実のように書くこと",
            "根拠のない緊急性の表現（「本日限定」「まもなく完売」）で購入を促すこと",
        ]),
        ("h2", "7. Cookie・トラッキングと拒否方法"),
        ("ul", [
            "アフィリエイトネットワークと販売店は、リンクのクリック時に Cookie を設定し、どのサイトから流入したか、購入・登録があったかを記録します。この Cookie は当サイトではなく各事業者のポリシーに従います。",
            "Cookie の保存期間はプログラムごとに異なり、通常1日から90日です。",
            "ブラウザの設定で Cookie をブロック・削除できます。その場合、一部の割引やポイントが適用されないことがありますが、記事の閲覧に制限はありません。",
            "パーソナライズ広告の拒否：<a href=\"https://adssettings.google.com\" rel=\"nofollow noopener\" target=\"_blank\">Google 広告設定</a> · <a href=\"https://www.aboutads.info/choices/\" rel=\"nofollow noopener\" target=\"_blank\">aboutads.info</a> · EU の方は <a href=\"https://www.youronlinechoices.com/\" rel=\"nofollow noopener\" target=\"_blank\">youronlinechoices.com</a>",
            "個人情報の取り扱い全般は<a href=\"/ja/privacy.html\">プライバシーポリシー</a>に記載しています。",
        ]),
        ("h2", "8. 広告との区別"),
        ("p", "Google AdSense の広告はアフィリエイトリンクとは別で、広告枠は記事本文と視覚的に分離しています。"
              "広告・提供の商品と料金は<a href=\"/ja/ad.html\">広告</a>ページに掲載しています。"),
        ("h2", "9. 表示基準と法的根拠"),
        ("ul", [
            "<strong>米国</strong> — 連邦取引委員会（FTC）の推薦・保証ガイド（16 CFR Part 255）に従い、アフィリエイト関係を明示します。",
            "<strong>EU・英国</strong> — 不公正取引慣行指令（UCPD）の商業的コミュニケーション表示要件に従います。",
            "<strong>韓国</strong> — 表示広告の公正化に関する法律の推薦・保証表示基準に従い、経済的利益関係を明示します。",
            "本ページは法的助言ではありません。各アフィリエイトプログラムの最新規約が優先します。",
        ]),
        ("h2", "10. お問い合わせと変更"),
        ("ul", [
            "アフィリエイト・広告に関するお問い合わせ：<a href=\"mailto:contact@insightbriefnews.com\">contact@insightbriefnews.com</a>（件名に「アフィリエイト」とご記入ください）",
            "本開示を変更する場合は、本ページに新しい施行日とともに掲載します。重要な変更はサイト上部でもお知らせします。",
        ]),
        ("note", "当サイトは韓国のインターネット新聞登録メディアではなく、独立系リサーチメディアです。編集方針は<a href=\"/ja/about.html\">紹介・編集方針</a>、"
                 "個人情報の取り扱いは<a href=\"/ja/privacy.html\">プライバシーポリシー</a>をご覧ください。お問い合わせ：<a href=\"mailto:contact@insightbriefnews.com\">contact@insightbriefnews.com</a>"),
    ],
}


def style_block():
    src = open(os.path.join(ROOT, "privacy.html"), encoding="utf-8").read()
    m = re.search(r"<style>.*?</style>", src, re.S)
    if not m:
        raise SystemExit("privacy.html 에서 <style> 블록을 찾지 못했습니다.")
    css = m.group(0)
    # 정책 페이지 공통: 언어 전환기·하단 법적 링크 줄
    css = css.replace(
        "</style>",
        "  .lang{display:flex;gap:10px;flex-wrap:wrap;font-size:12px;margin:0 0 18px}\n"
        "  .lang a{padding:3px 8px;border:1px solid var(--rule);border-radius:4px;color:var(--ink-3);text-decoration:none}\n"
        "  .lang a.is-on{background:var(--ink);border-color:var(--ink);color:#fff}\n"
        "  footer.site nav.legal{display:flex;gap:10px;flex-wrap:wrap}\n"
        "  header.site nav.top{display:flex;flex-wrap:wrap;align-items:center;gap:2px 0}\n"
        "  header.site nav.top a{margin-left:0;margin-right:16px}\n"
        "  @media(max-width:560px){header.site .wrap{padding-bottom:12px}header.site nav.top a{margin-right:14px;font-size:12.5px}}\n"
        "  @media(max-width:480px){header.site nav.top a{margin-left:0;margin-right:12px} main{padding-top:28px}}\n"
        "</style>",
    )
    return css


def build_page(code, policy_slug):
    L = LANGS[code]
    c = C[code]
    prefix = "/" + L["dir"] if L["dir"] else "/"
    url = BASE + prefix + policy_slug + ".html"

    nav = "".join('<a href="%s%s"%s>%s</a>' % (
        prefix, p, ' aria-current="page"' if p == policy_slug + ".html" else "", t) for p, t in L["nav"])
    lang_links = []
    for other in ("ko", "en", "zh", "ja"):
        o = LANGS[other]
        op = "/" + o["dir"] if o["dir"] else "/"
        cls = ' class="is-on" aria-current="true"' if other == code else ""
        hreflang = {"ko": "ko", "en": "en", "zh": "zh-Hans", "ja": "ja"}[other]
        label = {"ko": "KO", "en": "EN", "zh": "CN", "ja": "JP"}[other]
        lang_links.append('<a href="%s%s%s.html" hreflang="%s" lang="%s"%s>%s</a>' % (
            op, policy_slug, "", hreflang, hreflang, cls, label))
    body = ['<h1>%s</h1>' % L["h1"], '<p class="sub">%s</p>' % c["sub"],
            "<p>%s</p>" % c["intro"]]
    for kind, val in c["blocks"]:
        if kind == "h2":
            body.append("<h2>%s</h2>" % val)
        elif kind == "p":
            body.append("<p>%s</p>" % val)
        elif kind == "ul":
            body.append("<ul>" + "".join("<li>%s</li>" % x for x in val) + "</ul>")
        elif kind == "note":
            body.append('<div class="note">%s</div>' % val)
    foot = "".join('<a href="%s%s">%s</a>' % (prefix, p, t) for p, t in L["foot"])
    other_alt = "".join(
        '<link rel="alternate" hreflang="%s" href="%s%s%s.html">' % (
            {"ko": "ko", "en": "en", "zh": "zh-Hans", "ja": "ja"}[o],
            BASE, ("/" + LANGS[o]["dir"]) if LANGS[o]["dir"] else "/", policy_slug)
        for o in ("ko", "en", "zh", "ja"))

    html = """<!DOCTYPE html>
<html lang="%(htmlLang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-adsense-account" content="ca-pub-7853253075143438">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#17140f">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:type" content="website">
<meta property="og:url" content="%(url)s">
<meta property="og:locale" content="%(ogLocale)s">
<meta property="og:image" content="%(base)s/assets/img/og.png">
<meta name="twitter:image" content="%(base)s/assets/img/og.png">
<link rel="canonical" href="%(url)s">
%(alts)s
<link rel="alternate" hreflang="x-default" href="%(base)s/%(slug)s.html">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600;700;900&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
%(css)s
</head>
<body data-page="%(slug)s">
<header class="site">
  <div class="wrap">
    <a class="brand" href="%(prefix)s">INSIGHT BRIEF<small>%(h1)s</small></a>
    <nav class="top">%(nav)s</nav>
  </div>
</header>
<main>
  <div class="wrap">
    <nav class="lang" aria-label="Language">%(langs)s</nav>
%(body)s
  </div>
</main>
<footer class="site">
  <div class="wrap">
    <nav class="legal">%(foot)s</nav>
    <div>© 2026 INSIGHT BRIEF · insightbriefnews.com</div>
  </div>
</footer>
<!-- IB:CHAT-FLOAT -->
<script src="%(pfx)sassets/js/chat-float.js?v=20261217c" defer></script>
<!-- /IB:CHAT-FLOAT -->
</body>
</html>
""" % {
        "htmlLang": L["htmlLang"], "title": L["title"], "desc": L["desc"], "url": url,
        "ogLocale": L["ogLocale"], "base": BASE, "alts": other_alt, "css": style_block(),
        "prefix": prefix, "h1": L["h1"], "nav": nav, "langs": "".join(lang_links),
        "body": "\n    ".join(body), "foot": foot, "slug": policy_slug, "pfx": "../" * len(L["dir"].rstrip("/").split("/")) if L["dir"] else "",
    }
    path = os.path.join(ROOT, L["dir"], policy_slug + ".html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path


def build():
    out = []
    for code in ("ko", "en", "zh", "ja"):
        out.append(build_page(code, "affiliate-disclosure"))
    return out


if __name__ == "__main__":
    for p in build():
        print("  " + os.path.relpath(p, ROOT))
