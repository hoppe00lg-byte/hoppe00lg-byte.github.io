#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""상단 내비게이션(5개 대표 메뉴 드롭다운)의 단일 정의.

  · 모든 페이지(한국어 · /en/ · /zh/ · /ja/ · /a/ 기사 · tax.html · law.html)가
    같은 마크업을 쓰도록 여기서만 내용을 고칩니다.
  · tools/apply_nav.py       — 이미 있는 HTML 파일 전체에 반영
  · tools/i18n_pages.py      — /en/ /zh/ /ja/ 페이지를 만들 때 반영
  · tools/build_tax_pages.py — 국가별 세무·결산 페이지를 만들 때 반영
  · tools/build_sitemap_page.py — 사이트맵 페이지를 만들 때 반영

구조 (2026-11-24 재배치 · 2026-11-28 5번째 그룹 추가)
  그룹 6개 = 뉴스·리포트 / 투자·부동산 / 무역·조달·시황 / 세무·법률·툴 / 크리에이터·라이프 / 안내·사이트맵
  · 크리에이터·라이프(2026-11-28 사용자 요청): 푸터로 내렸던 만세력·로또·AI 음악·
    블로그/쇼츠·스타일·추천상품 6개를 상단 5번째 드롭다운으로 다시 모았습니다.
    /en/ /zh/ /ja/ 에서는 한글이 한 글자도 남지 않도록 언어별 라벨을 모두 적어 둡니다.

  · href 는 페이지 기준 상대 경로(prefix 를 붙여 완성)로 적습니다.
  · /en/ /zh/ /ja/ 에서는 한글이 한 글자도 남지 않도록 언어별 라벨을 모두 적어 둡니다.
  · global.html#portal 같은 해시 주소는 페이지 JS 가 해당 탭을 열어 줍니다
    (assets/js/global.js · assets/js/biz.js 의 hashchange 처리).
  · 무역서식 3종(PI·CI·PL)은 따로 바로가기를 두지 않고, 기존 무역서식이 있는
    biz.html ⑤ 무역서식(biz.html#trade)으로 들어가는 메뉴 한 줄로 합쳤습니다.
    그 안에서 PI·CI·PL 세 서식이 한 화면에 나란히 열립니다(2026-11-26 사용자 요청).
"""

# --- 그룹 정의 ---------------------------------------------------------------
# key, href(단독 링크일 때), label{언어}, items[{key, href, label{언어}}]
GROUPS = [
    {
        "key": "news",
        "label": {"ko": "뉴스·리포트", "en": "News", "zh": "新闻·报告", "ja": "ニュース"},
        "items": [
            {"key": "all", "href": "index.html",
             "label": {"ko": "전체 기사", "en": "All stories", "zh": "全部报道", "ja": "すべての記事"}},
            {"key": "ai", "href": "index.html?cat=ai",
             "label": {"ko": "AI·테크", "en": "AI & Tech", "zh": "AI·科技", "ja": "AI・テック"}},
            {"key": "economy", "href": "index.html?cat=economy",
             "label": {"ko": "경제·금융", "en": "Economy & Finance", "zh": "经济·金融", "ja": "経済・金融"}},
            {"key": "trade", "href": "index.html?cat=trade",
             "label": {"ko": "무역·원자재", "en": "Trade & Commodities", "zh": "贸易·原材料", "ja": "貿易・原材料"}},
            {"key": "fire", "href": "index.html?cat=fire",
             "label": {"ko": "재난·안전", "en": "Disaster & Safety", "zh": "灾难·安全", "ja": "災害・安全"}},
            {"key": "world", "href": "index.html?cat=world",
             "label": {"ko": "국제·지정학", "en": "World & Geopolitics", "zh": "国际·地缘", "ja": "国際・地政学"}},
            {"key": "property", "href": "index.html?cat=property",
             "label": {"ko": "부동산·생활세금", "en": "Property & Tax", "zh": "房产·个税", "ja": "不動産・税金"}},
            {"key": "energy", "href": "index.html?cat=energy",
             "label": {"ko": "에너지·전력·기후", "en": "Energy & Climate", "zh": "能源·气候", "ja": "エネルギー・気候"}},
            {"key": "health", "href": "index.html?cat=health",
             "label": {"ko": "바이오·헬스", "en": "Health & Bio", "zh": "生物·健康", "ja": "バイオ・健康"}},
            {"key": "culture", "href": "index.html?cat=culture",
             "label": {"ko": "K-컬쳐·엔터", "en": "K-Culture", "zh": "韩流·文化", "ja": "Kカルチャー"}},
            # 2026-12-11 사용자 확정: 커뮤니티(펨코·디시·더쿠·네이트판·엠팍·클리앙·보배드림+82쿡)
            # 인기글에서 출발한 화제·트렌드 섹션.
            {"key": "trends", "href": "index.html?cat=trends",
             "label": {"ko": "화제·트렌드", "en": "Trends & Buzz", "zh": "热门话题", "ja": "話題・トレンド"}},
            {"key": "weekly", "href": "index.html?cat=investigative",
             "label": {"ko": "주간 탐사보도", "en": "Weekly investigations", "zh": "每周调查报道", "ja": "週刊調査報道"}},
        ],
    },
    {
        # --- 2번째 그룹: 투자·부동산 (2026-11-30 사용자 확정) --------------------
        # 뉴스·리포트와 무역·조달·시황 사이에 두고, 부동산·토지 인사이트를 먼저 넣습니다.
        # 곧 추가될 주식·채권 투자 분석 센터도 이 그룹에 들어갑니다.
        "key": "invest",
        "label": {"ko": "투자·부동산", "en": "Invest & Real Estate",
                  "zh": "投资·房产", "ja": "投資・不動産"},
        "items": [
            # 2026-11-30: 주식·채권 투자 분석 센터(허브 + 계산기 7종)를 같은 그룹에 넣었습니다.
            {"key": "investment", "href": "investment.html",
             "label": {"ko": "주식·채권 투자 분석 센터", "en": "Stock & bond investment lab",
                       "zh": "股票·债券投资分析中心", "ja": "株式・債券 投資分析センター"}},
            {"key": "realestate", "href": "realestate.html",
             "label": {"ko": "부동산·토지 인사이트", "en": "Real estate & land insight",
                       "zh": "房地产·土地洞察", "ja": "不動産・土地インサイト"}},
            # 2026-12-17: 전세보증보험 보증료·가입한도 계산기 — HUG·HF·SGI, 공시가 126% 룰.
            {"key": "jeonse", "href": "jeonse-guarantee.html",
             "label": {"ko": "전세보증보험 보증료·한도", "en": "Jeonse deposit guarantee",
                       "zh": "全租保证金保证", "ja": "チョンセ保証料・限度"}},
            {"key": "inv-stock", "group": {"ko": "주식", "en": "Stocks", "zh": "股票", "ja": "株式"}},
            {"key": "stock-profit", "href": "stock-profit.html",
             "label": {"ko": "수익률·손익분기점", "en": "Return & break-even",
                       "zh": "收益率·保本点", "ja": "リターン・損益分岐"}},
            {"key": "stock-avg", "href": "stock-avg.html",
             "label": {"ko": "평단가·물타기", "en": "Average cost & averaging down",
                       "zh": "均价·补仓", "ja": "平均単価・買い増し"}},
            {"key": "stock-target", "href": "stock-target.html",
             "label": {"ko": "목표주가·목표수익률", "en": "Target price & return",
                       "zh": "目标价·目标收益", "ja": "目標株価・リターン"}},
            {"key": "stock-dividend", "href": "stock-dividend.html",
             "label": {"ko": "배당금·재투자 복리", "en": "Dividends & reinvestment",
                       "zh": "股息·再投资复利", "ja": "配当・再投資の複利"}},
            {"key": "inv-bond", "group": {"ko": "채권", "en": "Bonds", "zh": "债券", "ja": "債券"}},
            {"key": "bond-ytm", "href": "bond-ytm.html",
             "label": {"ko": "채권 YTM·세후 이자", "en": "Bond YTM & after-tax interest",
                       "zh": "债券 YTM·税后利息", "ja": "債券YTM・税引後利息"}},
            {"key": "bond-price", "href": "bond-price.html",
             "label": {"ko": "채권 가격·듀레이션", "en": "Bond price & duration",
                       "zh": "债券价格·久期", "ja": "債券価格・デュレーション"}},
            {"key": "inv-alloc", "group": {"ko": "자산배분", "en": "Allocation", "zh": "资产配置", "ja": "資産配分"}},
            {"key": "portfolio", "href": "portfolio.html",
             "label": {"ko": "주식·채권·현금 배분", "en": "Stock, bond & cash mix",
                       "zh": "股票·债券·现金配置", "ja": "株式・債券・現金の配分"}},
            # 2026-12-20: ITLG 가짜 토큰 판별기 — Base·Solana 사칭 주소 확인·보유 수량 시나리오·P2P 5단계.
            {"key": "itlg", "href": "itlg.html",
             "label": {"ko": "ITLG 가짜 토큰 판별기", "en": "ITLG fake token checker",
                       "zh": "ITLG 假代币识别器", "ja": "ITLG 偽トークン判定"}},
        ],
    },
    {
        "key": "trade",
        "label": {"ko": "무역·조달·시황", "en": "Trade & Procurement",
                  "zh": "贸易·采购·行情", "ja": "貿易・調達・市況"},
        "items": [
            # 무역서식 3종 — ⑤ 무역서식 한 곳(PI·CI·PL 카드가 나란히 있는 화면)으로.
            {"key": "tdoc", "href": "biz.html#trade",
             "label": {"ko": "무역서식 (PI·CI·PL)", "en": "Trade documents (PI·CI·PL)",
                       "zh": "贸易单据 (PI·CI·PL)", "ja": "貿易書式 (PI·CI·PL)"}},
            {"key": "freight", "href": "freight.html",
             "label": {"ko": "해상운임·물류비 비교", "en": "Freight & landing cost",
                       "zh": "海运运价·物流成本", "ja": "海上運賃・物流コスト"}},
            {"key": "sourcing", "href": "sourcing.html",
             "label": {"ko": "글로벌 소싱·도착원가 계산기", "en": "Global sourcing & landed cost",
                       "zh": "全球采购·到岸成本计算", "ja": "グローバル調達・着地原価計算"}},
            {"key": "market", "href": "market.html",
             "label": {"ko": "원자재·환율 시황판", "en": "Commodities & FX board",
                       "zh": "原材料·汇率行情板", "ja": "原材料・為替市況板"}},
            {"key": "portal", "href": "global.html#portal",
             "label": {"ko": "조달청·기업검증 포털", "en": "Procurement & company checks",
                       "zh": "采购厅·企业验证门户", "ja": "調達庁・企業審査ポータル"}},
            # 무역 조회 사이트 30선 (2026-12-13) — 관세·원산지·바이어·물류·지재권 조회 창구 모음.
            {"key": "trade-dir", "href": "trade-directory.html",
             "label": {"ko": "무역 조회 사이트 30선", "en": "Trade lookup sites (30)",
                       "zh": "贸易查询网站 30 选", "ja": "貿易照会サイト30選"}},
            # 바이어 발굴 사이트 36선 (2026-12-15) — 8묶음 36곳과 6단계 발굴 순서.
            {"key": "buyer36", "href": "trade-sites-36.html",
             "label": {"ko": "바이어 발굴 사이트 36선", "en": "Buyer-finding sites (36)",
                       "zh": "客户开发网站 36 选", "ja": "バイヤー開拓サイト36選"}},
            {"key": "email", "href": "global.html#email",
             "label": {"ko": "무역 이메일", "en": "Trade email writer",
                       "zh": "贸易邮件撰写", "ja": "貿易メール作成"}},
            {"key": "trip", "href": "global.html#trip",
             "label": {"ko": "출장 허브", "en": "Business trip hub",
                       "zh": "出差中心", "ja": "出張ハブ"}},
            {"key": "cbam", "href": "cbam-calculator.html",
             "label": {"ko": "EU CBAM 인증서 비용", "en": "EU CBAM certificate cost",
                       "zh": "EU CBAM 证书成本", "ja": "EU CBAM 証明書コスト"}},
            {"key": "dutytax", "href": "travel-duty.html",
             "label": {"ko": "여행자 휴대품 관세", "en": "Traveler customs duty",
                       "zh": "旅客携带品关税", "ja": "旅行者の携帯品関税"}},
            # 2026-12-16: 해외직구 관부가세 계산기 — 목록통관 150달러·미국 200달러·합산과세.
            {"key": "cdutytax", "href": "customs-duty.html",
             "label": {"ko": "해외직구 관부가세", "en": "Direct-purchase duty & VAT",
                       "zh": "海淘关税·增值税", "ja": "海外通販の関税・VAT"}},
            {"key": "cost", "href": "biz.html#cost",
             "label": {"ko": "마진·원가·자금 계산기", "en": "Margin, cost & cash calculator",
                       "zh": "利润·成本·资金计算器", "ja": "粗利・原価・資金計算"}},
            {"key": "mfgcost", "href": "mfg-cost.html",
             "label": {"ko": "제조·외주 원가 산출기", "en": "Make-or-buy cost calculator",
                       "zh": "自制·外协成本计算", "ja": "内製・外注 原価計算"}},
            {"key": "resell", "href": "resell.html",
             "label": {"ko": "직구·중고 리셀 마진 계산기", "en": "Resell margin calculator",
                       "zh": "海淘·二手转售利润计算", "ja": "海外購入・中古リセール粗利計算"}},
            {"key": "seller", "href": "seller.html",
             "label": {"ko": "셀러·마케터 툴", "en": "Seller & marketer tools",
                       "zh": "卖家·营销工具", "ja": "セラー・マーケター向けツール"}},
            # 셀러 무료 도구 3종 (2026-12-02) — 상품명 SEO / 경쟁사 마진 / 썸네일 배지
            {"key": "seller-seo", "href": "seller-seo.html",
             "label": {"ko": "상품명 SEO·상세 카피", "en": "Product name SEO & copy",
                       "zh": "商品名 SEO·详情文案", "ja": "商品名SEO・詳細コピー"}},
            {"key": "seller-margin", "href": "seller-margin.html",
             "label": {"ko": "경쟁사 가격·마진", "en": "Competitor price & margin",
                       "zh": "竞品价格·利润", "ja": "競合価格・粗利"}},
            {"key": "seller-thumb", "href": "seller-thumb.html",
             "label": {"ko": "썸네일 배지·리사이즈", "en": "Thumbnail badge & resize",
                       "zh": "缩略图徽章·尺寸", "ja": "サムネイルバッジ・サイズ"}},
            {"key": "margin", "href": "margin-kr.html",
             "label": {"ko": "국내 마진·ROAS 손익분기", "en": "KR margin & break-even ROAS",
                       "zh": "韩国利润·保本 ROAS", "ja": "国内粗利・損益分岐ROAS"}},
            {"key": "review", "href": "review-reply.html",
             "label": {"ko": "리뷰 답글 생성기", "en": "Review reply generator",
                       "zh": "评论回复生成器", "ja": "レビュー返信ジェネレーター"}},
            # AI 검색(GEO·AEO) 진단 + GEO 원고 생성기 (2026-12-01) — 셀러·마케터 도구 옆에 둡니다.
            {"key": "geo", "href": "geo.html",
             "label": {"ko": "AI 검색·GEO 진단기", "en": "AI search & GEO checker",
                       "zh": "AI 搜索·GEO 诊断器", "ja": "AI検索・GEO診断ツール"}},
            # 상권·타깃 마케팅 리포트 (2026-12-02 nav_spec 에 편입 — 이전에는 페이지에만 직접 넣혀 있었습니다)
            {"key": "area", "href": "area-marketing.html",
             "label": {"ko": "상권·타깃 마케팅 리포트", "en": "Area marketing report",
                       "zh": "商圈·目标报告", "ja": "商圏・ターゲットレポート"}},
            {"key": "exhibitions", "href": "exhibitions.html",
             "label": {"ko": "글로벌 전시회 캘린더", "en": "Global exhibition calendar",
                       "zh": "全球展会日历", "ja": "世界の展示会カレンダー"}},
        ],
    },
    {
        "key": "life",
        "label": {"ko": "세무·법률·툴", "en": "Tax, Law & Tools", "zh": "税务·法律·工具", "ja": "税務・法律・ツール"},
        "items": [
            {"key": "tax", "href": "tax.html",
             "label": {"ko": "세금·연봉·건보 계산기", "en": "Tax, salary & health insurance",
                       "zh": "税金·年薪·健康保险", "ja": "税金・年収・社会保険"}},
            {"key": "salary", "href": "salary.html",
             "label": {"ko": "급여·최저임금·4대보험", "en": "Payroll, minimum wage & insurance",
                       "zh": "工资·最低工资·四大保险", "ja": "給与・最低賃金・社会保険"}},
            {"key": "visa", "href": "visa-work.html",
             "label": {"ko": "외국인 비자·급여", "en": "Visa & payroll (foreign)",
                       "zh": "外国人签证·工资", "ja": "外国人ビザ・給与"}},
            {"key": "cartax", "href": "car-tax.html",
             "label": {"ko": "자동차세 계산기", "en": "Car tax calculator",
                       "zh": "汽车税计算器", "ja": "自動車税計算機"}},
            {"key": "dependent", "href": "health-dependent.html",
             "label": {"ko": "건강보험 피부양자 자격", "en": "Health insurance dependent status",
                       "zh": "健康保险被抚养人资格", "ja": "健康保険 被扶養者資格"}},
            # 2026-12-19: 퇴직 후 건강보험 임의계속가입 보험료·신청 기한 계산기
            {"key": "healthcont", "href": "health-continuation.html",
             "label": {"ko": "건강보험 임의계속가입", "en": "Health cover after leaving a job",
                       "zh": "健康保险自愿继续参保", "ja": "健康保険 任意継続加入"}},
            # 2026-12-15: 2026년 귀속 신용카드 등 소득공제(12월 결제 전략) 계산기
            {"key": "carddeduct", "href": "card-deduction.html",
             "label": {"ko": "신용카드 소득공제·12월 전략", "en": "Card income deduction (Dec)",
                       "zh": "信用卡所得扣除", "ja": "カード所得控除"}},
            # 2026-12-20: 월세 세액공제 계산기 — 전입일 일할·주말부부 배우자·2027년 1,400만 원 한도.
            {"key": "rentcredit", "href": "rent-credit.html",
             "label": {"ko": "월세 세액공제", "en": "Monthly rent tax credit",
                       "zh": "月租税额扣除", "ja": "家賃税額控除"}},
            # 2026-12-21: 연금저축·IRP 세액공제 계산기 — 12월 31일 마감·남은 한도·ISA 만기 전환·결정세액 한도.
            {"key": "pensioncredit", "href": "pension-credit.html",
             "label": {"ko": "연금저축·IRP 세액공제", "en": "Pension & IRP tax credit",
                       "zh": "养老储蓄·IRP税额扣除", "ja": "年金貯蓄・IRP税額控除"}},
            # 2026-12-22: 기부금 세액공제 계산기 — 12월 31일 마감·고향사랑 40%·10년 이월공제.
            {"key": "donationcredit", "href": "donation-credit.html",
             "label": {"ko": "기부금 세액공제", "en": "Donation tax credit",
                       "zh": "捐赠税额扣除", "ja": "寄付金税額控除"}},
            # 2026-12-24: 교육비 세액공제 계산기 — 자녀 300만·900만 한도·초등 예능학원·학자금대출.
            {"key": "educationcredit", "href": "education-credit.html",
             "label": {"ko": "교육비 세액공제", "en": "Education expense credit",
                       "zh": "教育费税额扣除", "ja": "教育費税額控除"}},
            # 2026-12-26: 자녀·출산·입양 세액공제 계산기 — 9세 이상·2017년생 제외·출산 30/50/70만·혼인 50만.
            {"key": "childcredit", "href": "child-tax-credit.html",
             "label": {"ko": "자녀·출산·입양 세액공제", "en": "Child & birth tax credit",
                       "zh": "子女·生育税额扣除", "ja": "子・出産 税額控除"}},
            {"key": "insurance", "href": "insurance.html",
             "label": {"ko": "실손·자동차보험 계산기", "en": "Indemnity & car insurance",
                       "zh": "实损·车险计算器", "ja": "実損・自動車保険計算"}},
            {"key": "law", "href": "law.html",
             "label": {"ko": "법률·계약서·내용증명", "en": "Contracts & demand letters",
                       "zh": "法律·合同·催告书", "ja": "法律・契約書・内容証明"}},
            {"key": "forms", "href": "forms.html",
             "label": {"ko": "서식·전자서명 138종", "en": "Forms & e-signature (138)",
                       "zh": "表单·电子签名 138种", "ja": "書式・電子署名 138種"}},
            # 생활·엔터테인먼트 도구(만세력·로또·AI 음악·블로그 스튜디오·스타일·추천 상품)는
            # 아래 '크리에이터·라이프' 그룹으로 모았습니다(2026-11-28 사용자 요청).
        ],
    },
    {
        # --- 5번째 그룹: 크리에이터 · 라이프 (2026-11-28) -----------------------
        # 푸터로 내렸던 생활·엔터 도구 6개를 다시 상단으로 모은 그룹입니다.
        # 뉴스·시황·무역·세무 같은 전문 메뉴와 섞이지 않게 맨 뒤(안내 앞)에 둡니다.
        "key": "creator",
        "label": {"ko": "크리에이터 · 라이프", "en": "Creator & Life",
                  "zh": "创作者 · 生活", "ja": "クリエイター・生活"},
        "items": [
            # 2026-12-06: BRIEF 스토어·자료실(자체 상품 + 외부 판매자 입점)을 맨 앞에 둡니다.
            {"key": "store", "href": "store.html",
             "label": {"ko": "브리프 스토어·자료실", "en": "BRIEF Store",
                       "zh": "BRIEF 商店", "ja": "BRIEF ストア"}},
            {"key": "saju", "href": "saju.html",
             "label": {"ko": "만세력·2027 신년운세", "en": "Saju chart & 2027 forecast",
                       "zh": "四柱排盘·2027运势", "ja": "四柱推命・2027年運勢"}},
            {"key": "lotto", "href": "lotto.html",
             "label": {"ko": "로또 6/45 번호 생성기", "en": "Lotto 6/45 number generator",
                       "zh": "彩票 6/45 选号器", "ja": "ロト6/45 数字生成"}},
            {"key": "music", "href": "music.html",
             "label": {"ko": "AI 음악·BGM 생성기", "en": "AI music & BGM maker",
                       "zh": "AI 音乐·BGM 生成器", "ja": "AI音楽・BGM作成"}},
            {"key": "creator", "href": "creator.html",
             "label": {"ko": "블로그·쇼츠 스튜디오", "en": "Blog & Shorts studio",
                       "zh": "博客·短视频工作室", "ja": "ブログ・ショート動画制作"}},
            {"key": "adsense", "href": "adsense.html",
             "label": {"ko": "애드센스 수익·승인 진단", "en": "AdSense earnings & approval",
                       "zh": "AdSense 收益·审核诊断", "ja": "AdSense 収益・承認診断"}},
            {"key": "style", "href": "style.html",
             "label": {"ko": "체형·스타일 추천", "en": "Style & outfit brief",
                       "zh": "体型·穿搭推荐", "ja": "体型・スタイル提案"}},
            {"key": "links", "href": "links.html",
             "label": {"ko": "추천 상품·용품 (쿠팡)", "en": "Gear picks (Coupang)",
                       "zh": "推荐商品·用品 (Coupang)", "ja": "おすすめ商品・用品 (Coupang)"}},
        ],
    },
    {
        "key": "guide",
        "label": {"ko": "안내·사이트맵", "en": "Guide & Sitemap",
                  "zh": "介绍·网站地图", "ja": "案内・サイトマップ"},
        "items": [
            {"key": "sitemap", "href": "sitemap.html",
             "label": {"ko": "사이트맵", "en": "Sitemap", "zh": "网站地图", "ja": "サイトマップ"}},
            {"key": "about", "href": "about.html",
             "label": {"ko": "매체 소개", "en": "About us", "zh": "媒体介绍", "ja": "媒体紹介"}},
            {"key": "ad", "href": "ad.html",
             "label": {"ko": "광고·제휴", "en": "Advertise & partner", "zh": "广告·合作", "ja": "広告・提携"}},
            {"key": "contact", "href": "contact.html",
             "label": {"ko": "제보·문의", "en": "Tips & contact", "zh": "爆料·咨询", "ja": "情報提供・お問い合わせ"}},
        ],
    },
]

# --- 현재 페이지 표시 ---------------------------------------------------------
# 파일 이름 → (그룹 key, 하위 key)
FILE_ACTIVE = {
    "index.html": ("news", "all"),
    "article.html": ("news", None),
    "market.html": ("trade", "market"),
    "freight.html": ("trade", "freight"),
    "sourcing.html": ("trade", "sourcing"),
    "mfg-cost.html": ("trade", "mfgcost"),
    "resell.html": ("trade", "resell"),
    "global.html": ("trade", "email"),
    "biz.html": ("trade", None),
    "travel-duty.html": ("trade", "dutytax"),
    "customs-duty.html": ("trade", "cdutytax"),
    "cbam-calculator.html": ("trade", "cbam"),
    "car-tax.html": ("life", "cartax"),
    "health-dependent.html": ("life", "dependent"),
    "health-continuation.html": ("life", "healthcont"),
    "card-deduction.html": ("life", "carddeduct"),
    "rent-credit.html": ("life", "rentcredit"),
    "pension-credit.html": ("life", "pensioncredit"),
    "donation-credit.html": ("life", "donationcredit"),
    "education-credit.html": ("life", "educationcredit"),
    "child-tax-credit.html": ("life", "childcredit"),
    "seller.html": ("trade", "seller"),
    "margin-kr.html": ("trade", "margin"),
    "seller-seo.html": ("trade", "seller-seo"),
    "seller-margin.html": ("trade", "seller-margin"),
    "seller-thumb.html": ("trade", "seller-thumb"),
    "realestate.html": ("invest", "realestate"),
    "jeonse-guarantee.html": ("invest", "jeonse"),
    "investment.html": ("invest", "investment"),
    "stock-profit.html": ("invest", "stock-profit"),
    "stock-avg.html": ("invest", "stock-avg"),
    "stock-target.html": ("invest", "stock-target"),
    "stock-dividend.html": ("invest", "stock-dividend"),
    "bond-ytm.html": ("invest", "bond-ytm"),
    "bond-price.html": ("invest", "bond-price"),
    "portfolio.html": ("invest", "portfolio"),
    "itlg.html": ("invest", "itlg"),
    "review-reply.html": ("trade", "review"),
    "geo.html": ("trade", "geo"),
    "exhibitions.html": ("trade", "exhibitions"),
    "trade-directory.html": ("trade", "trade-dir"),
    "trade-sites-36.html": ("trade", "buyer36"),
    "experts.html": ("trade", None),
    "tax.html": ("life", "tax"),
    "salary.html": ("life", "salary"),
    "visa-work.html": ("life", "visa"),
    "insurance.html": ("life", "insurance"),
    "law.html": ("life", "law"),
    "forms.html": ("life", "forms"),
    "store.html": ("creator", "store"),
    "saju.html": ("creator", "saju"),
    "lotto.html": ("creator", "lotto"),
    "music.html": ("creator", "music"),
    "creator.html": ("creator", "creator"),
    "adsense.html": ("creator", "adsense"),
    "style.html": ("creator", "style"),
    "links.html": ("creator", "links"),
    "sitemap.html": ("guide", "sitemap"),
    "about.html": ("guide", "about"),
    "ad.html": ("guide", "ad"),
    "contact.html": ("guide", "contact"),
}

LANGS = ("ko", "en", "zh", "ja")

CARET = ('<svg class="nav-caret" viewBox="0 0 10 6" aria-hidden="true" focusable="false">'
         '<path d="M1 1.2 5 5l4-3.8" fill="none" stroke="currentColor" stroke-width="1.4" '
         'stroke-linecap="round" stroke-linejoin="round"></path></svg>')


def label(item, lang):
    return item["label"].get(lang) or item["label"]["ko"]


def esc(value):
    """마크업·속성에 넣을 라벨 이스케이프(& → &amp; 등)."""
    return (str(value).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def href_for(href, prefix="", home=None):
    """내비 링크 주소를 만듭니다.
    index.html 로 끝나는 주소는 폴더 주소(home)로 바꿉니다 —
    '/index.html' 대신 '/' (언어판은 '/en/')로 통일하기 위해서입니다(2026-11-28)."""
    home = home or prefix or "./"
    if href is None:
        return home
    if href == "index.html":
        return home
    if href.startswith("index.html"):
        return home + href[len("index.html"):]
    return (prefix or "") + href


def render(lang="ko", prefix="", active=None):
    """상단 내비 <ul id="site-nav"> 전체 마크업을 돌려줍니다.

    lang   : ko | en | zh | ja
    prefix : '..'/'../..' 등 상대 경로 접두사 ('' 이면 같은 폴더, 끝의 '/' 는 있어도 없어도 됩니다)
    active : (그룹 key, 하위 key) — 없으면 표시하지 않음
    """
    if lang not in LANGS:
        lang = "ko"
    prefix = (prefix or "").strip()
    if prefix and not prefix.endswith("/"):
        prefix += "/"
    home = prefix or "./"   # index.html 대신 폴더 주소("/" · "../" · "./")를 씁니다.
    act_group, act_sub = (active or (None, None))

    out = ["<ul class=\"nav\" id=\"site-nav\">"]
    for g in GROUPS:
        key = g["key"]
        g_on = (key == act_group)
        if not g["items"]:
            cls = "nav-top is-active" if g_on else "nav-top"
            cur = " aria-current=\"page\"" if g_on else ""
            out.append("      <li class=\"nav-group nav-group-single\" data-nav=\"%s\">" % key)
            out.append("        <a class=\"%s\" href=\"%s\"%s>%s</a>"
                       % (cls, href_for(g["href"], prefix, home), cur, esc(label(g, lang))))
            out.append("      </li>")
            continue

        pid = "nav-" + key
        top_cls = "nav-top is-active" if g_on else "nav-top"
        out.append("      <li class=\"nav-group\" data-nav=\"%s\">" % key)
        out.append("        <button class=\"%s\" type=\"button\" aria-expanded=\"false\" "
                   "aria-haspopup=\"true\" aria-controls=\"%s\">%s%s</button>"
                   % (top_cls, pid, esc(label(g, lang)), CARET))
        out.append("        <div class=\"nav-panel\" id=\"%s\" role=\"group\" aria-label=\"%s\">"
                   % (pid, esc(label(g, lang))))
        for it in g["items"]:
            head = it.get("group")
            if head:
                out.append("          <span class=\"nav-head\">%s</span>"
                           % esc(head.get(lang) or head["ko"]))
            # href 가 없는 항목은 하위 묶음 제목(nav-head)만 찍고 건너뜁니다.
            if not it.get("href"):
                continue
            on = g_on and it["key"] == act_sub
            a_cls = " class=\"is-active\"" if on else ""
            cur = " aria-current=\"page\"" if on else ""
            badge = it.get("badge")
            text = ("<span class=\"nav-badge\">%s</span>" % esc(badge) if badge else "") + esc(label(it, lang))
            out.append("          <a href=\"%s\" data-nav-key=\"%s\"%s%s>%s</a>"
                       % (href_for(it["href"], prefix, home), it["key"], a_cls, cur, text))
        out.append("        </div>")
        out.append("      </li>")
    out.append("    </ul>")
    return "\n".join(out)


def active_for(path_rel):
    """페이지 상대 경로('tax.html', 'en/a/x.html', 'a/x.html') → active 튜플."""
    name = path_rel.split("/")[-1]
    if "/a/" in "/" + path_rel:
        return ("news", None)
    return FILE_ACTIVE.get(name, (None, None))


if __name__ == "__main__":
    import sys
    lang = sys.argv[1] if len(sys.argv) > 1 else "ko"
    print(render(lang, "", ("life", "tax")))
