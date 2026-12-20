#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""이용약관(Terms of Service) 4개국어 페이지를 만듭니다.

  python3 tools/build_terms_pages.py

만드는 파일
  /terms.html       (ko)
  /en/terms.html
  /zh/terms.html
  /ja/terms.html

· 스토어 판매자(제이엔케이코리아) 직판 상품의 거래 조건과 함께, 웹진 기사·무료 도구의
  이용 조건(11항)을 함께 담습니다.
· 개인정보처리방침(/privacy.html)·제휴 고지(/affiliate-disclosure.html)와 같은
  손으로 관리하는 정적 페이지 계열이라 i18n_pages.py 의 자동 번역 대상이 아닙니다.
  문구는 이 파일에서 직접 고칩니다.
· 디자인(인라인 CSS)은 privacy.html 의 <style> 블록을 가져다 씁니다.
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BASE = "https://insightbriefnews.com"
EFFECTIVE = {"ko": "2026년 12월 21일", "en": "21 December 2026", "zh": "2026年12月21日", "ja": "2026年12月21日"}

LANGS = {
    "ko": {
        "dir": "", "htmlLang": "ko", "ogLocale": "ko_KR",
        "title": "이용약관 — INSIGHT BRIEF",
        "desc": "인사이트 브리프 이용약관: 스토어 판매자 정보, 주문과 결제, 디지털 상품의 제공과 청약철회·환불 기준, 웹진 기사·무료 도구의 이용 조건, 분쟁 해결 절차를 안내합니다.",
        "h1": "이용약관",
        "sub": "시행일 %s · 인사이트 브리프(insightbriefnews.com) · 스토어 판매자: 제이엔케이코리아" % EFFECTIVE["ko"],
        "nav": [("", "홈"), ("about.html", "소개"), ("store.html", "스토어"), ("privacy.html", "개인정보처리방침"),
                ("terms.html", "이용약관"), ("contact.html", "제보·문의")],
        "foot": [("", "홈"), ("about.html", "소개 · 편집 원칙"), ("store.html", "스토어"),
                 ("privacy.html", "개인정보처리방침"), ("terms.html", "이용약관"),
                 ("affiliate-disclosure.html", "제휴 마케팅 고지"), ("contact.html", "제보 · 문의")],
    },
    "en": {
        "dir": "en/", "htmlLang": "en", "ogLocale": "en_US",
        "title": "Terms of Service — INSIGHT BRIEF",
        "desc": "INSIGHT BRIEF terms of service: store seller information, orders and payment, delivery and refunds of digital products, use of newsroom articles and free tools, and dispute resolution.",
        "h1": "Terms of Service",
        "sub": "Effective %s · INSIGHT BRIEF (insightbriefnews.com) · Store seller: JNK Korea" % EFFECTIVE["en"],
        "nav": [("", "Home"), ("about.html", "About"), ("store.html", "Store"), ("privacy.html", "Privacy"),
                ("terms.html", "Terms"), ("contact.html", "Contact")],
        "foot": [("", "Home"), ("about.html", "About & editorial policy"), ("store.html", "Store"),
                 ("privacy.html", "Privacy Policy"), ("terms.html", "Terms of Service"),
                 ("affiliate-disclosure.html", "Affiliate Disclosure"), ("contact.html", "Contact")],
    },
    "zh": {
        "dir": "zh/", "htmlLang": "zh-Hans", "ogLocale": "zh_CN",
        "title": "使用条款 — INSIGHT BRIEF",
        "desc": "INSIGHT BRIEF 使用条款：商店销售方信息、订单与支付、数字商品的提供与撤回·退款标准、报道与免费工具的使用条件及争议解决程序。",
        "h1": "使用条款",
        "sub": "生效日期 %s · INSIGHT BRIEF（insightbriefnews.com） · 商店销售方：JNK Korea" % EFFECTIVE["zh"],
        "nav": [("", "首页"), ("about.html", "关于"), ("store.html", "商店"), ("privacy.html", "隐私政策"),
                ("terms.html", "使用条款"), ("contact.html", "联系")],
        "foot": [("", "首页"), ("about.html", "关于 · 编辑原则"), ("store.html", "商店"),
                 ("privacy.html", "隐私政策"), ("terms.html", "使用条款"),
                 ("affiliate-disclosure.html", "联盟营销披露"), ("contact.html", "联系")],
    },
    "ja": {
        "dir": "ja/", "htmlLang": "ja", "ogLocale": "ja_JP",
        "title": "利用規約 — INSIGHT BRIEF",
        "desc": "INSIGHT BRIEF 利用規約：ストア販売者情報、注文と決済、デジタル商品の提供と撤回・返金の基準、記事と無料ツールの利用条件、紛争解決の手続き。",
        "h1": "利用規約",
        "sub": "施行日 %s · INSIGHT BRIEF（insightbriefnews.com） · ストア販売者：JNK Korea" % EFFECTIVE["ja"],
        "nav": [("", "ホーム"), ("about.html", "紹介"), ("store.html", "ストア"), ("privacy.html", "プライバシーポリシー"),
                ("terms.html", "利用規約"), ("contact.html", "お問い合わせ")],
        "foot": [("", "ホーム"), ("about.html", "紹介・編集方針"), ("store.html", "ストア"),
                 ("privacy.html", "プライバシーポリシー"), ("terms.html", "利用規約"),
                 ("affiliate-disclosure.html", "アフィリエイト開示"), ("contact.html", "お問い合わせ")],
    },
}

# 본문은 공통 블록 목록으로 두고 언어별 문구를 채웁니다.
# 블록: ("p"|"h2"|"ul"|"note", 값) · ("table", [(th, td), ...])
C = {}

C["ko"] = {
    "intro": "이 약관은 인사이트 브리프(insightbriefnews.com, 이하 “사이트”)의 기사·도표·무료 도구와 인사이트 브리프 스토어(이하 “스토어”)에서 제이엔케이코리아(이하 “판매자”)가 직접 판매하는 상품·서비스의 이용 조건, 그리고 이용자와 사이트·판매자 사이의 권리·의무를 정합니다. 외부 판매자가 입점해 파는 상품에는 그 판매자의 약관이 적용됩니다. 이 약관에 동의하지 않으시면 사이트의 유료 서비스를 이용하실 수 없습니다.",
    "blocks": [
        ("h2", "1. 판매자 정보"),
        ("table", [
            ("상호", "제이엔케이코리아"),
            ("대표자", "김정수"),
            ("사업자등록번호", "206-23-26271"),
            ("통신판매업 신고", "제2026-서울금천-2559호"),
            ("사업장 주소", "서울특별시 금천구 디지털로10길 37, 아스크타워 16층 1632호(가산동)"),
            ("고객센터", '<a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> · <a href="tel:+821093818621">010-9381-8621</a> (평일 10:00~18:00)'),
        ]),
        ("h2", "2. 상품의 구분"),
        ("ul", [
            "<strong>자체 판매 상품</strong> — 판매자가 직접 만들고 지원하는 설치형 프로그램, 전자책(PDF), 음원 라이선스, 리포트·진단 서비스. 결제·배송·환불의 당사자는 판매자입니다.",
            "<strong>크몽 입점 상품</strong> — 크몽(kmong.com)에서 결제되는 상품. 결제·배송·환불의 당사자는 크몽이며, 이 약관은 적용되지 않습니다.",
            "<strong>외부 판매자 상품</strong> — 승인된 판매자가 자기 결제 수단으로 파는 상품. 스토어는 상품을 소개하고 판매처로 연결할 뿐 결제의 당사자가 아니며, 결제·배송·환불은 해당 판매자의 약관을 따릅니다.",
        ]),
        ("h2", "3. 주문과 계약의 성립"),
        ("ul", [
            "이용자가 주문서를 보내면 판매자가 영업일 1일 안에 결제 방법·금액·전달 일정을 회신합니다. 회신과 결제 확인이 끝난 때 계약이 성립합니다.",
            "주문 내용과 실제 상품이 다르거나 재고·제작 일정상 제공이 어려우면, 판매자는 결제 전에 이를 알리고 주문을 취소할 수 있습니다.",
            "세금계산서가 필요한 사업자 구매는 주문서에 사업자등록번호와 담당자 연락처를 적어 주시면 결제 후 발행합니다.",
        ]),
        ("h2", "4. 결제 수단"),
        ("p", "자체 판매 상품은 신용·체크카드, 계좌이체, 네이버페이, 카카오페이, 토스페이로 결제할 수 있습니다. 결제는 전자지급결제대행사(PG)의 결제창에서 이뤄지며, 판매자는 이용자의 카드번호·계좌 비밀번호를 받지 않고 저장하지 않습니다."),
        ("p", "결제 수단별 한도·수수료는 카드사와 간편결제 사업자의 정책을 따릅니다. 표시 가격에는 부가가치세가 포함되어 있습니다."),
        ("h2", "5. 상품의 제공"),
        ("ul", [
            "<strong>설치형 프로그램</strong> — 결제 확인 후 1~7영업일 안에 설치 파일·가이드·설치 지원을 이메일로 보내 드립니다. 패키지에 따라 원격 지원 1회가 포함됩니다.",
            "<strong>전자책·리포트(PDF)</strong> — 결제 확인 후 즉시 또는 2~3영업일 안에 다운로드 링크로 제공합니다.",
            "<strong>음원 라이선스</strong> — 결제 확인 후 2~4영업일 안에 음원 파일과 이용허락 확인서를 제공합니다.",
            "<strong>진단·대행 서비스</strong> — 상품 페이지에 적힌 기간(예: 5~7영업일) 안에 결과물을 제공합니다.",
        ]),
        ("p", "제공 기간이 지나도 상품을 받지 못한 경우, 이용자는 판매자에게 이행을 요구하거나 계약을 취소하고 대금을 돌려받을 수 있습니다."),
        ("h2", "6. 청약철회와 환불"),
        ("p", "이용자는 전자상거래법 제17조에 따라 상품을 받은 날부터 7일 안에 청약철회를 할 수 있습니다. 다만 같은 법 제17조 제2항에 따라 다음 상품은 청약철회가 제한되며, 판매자는 주문 전에 이를 알리고 동의를 받습니다."),
        ("ul", [
            "<strong>즉시 제공되는 디지털 콘텐츠</strong>(이용허락 확인서가 함께 제공되는 음원 파일, 결제 즉시 다운로드되는 PDF) — 제공이 시작되면 청약철회가 제한됩니다. 파일을 받기 전에는 취소할 수 있습니다.",
            "<strong>이용자의 요청으로 제작이 시작된 주문 제작 상품</strong>(맞춤 로고송·맞춤 문장팩·맞춤 설정 시트 등) — 제작이 시작되면 청약철회가 제한됩니다.",
            "<strong>설치·실행으로 내용이 확인되는 프로그램</strong> — 설치 파일을 내려받아 실행한 뒤에는 청약철회가 제한됩니다. 다만 설치 전·실행 전에는 취소할 수 있습니다.",
        ]),
        ("p", "위 제한에 해당하지 않는 상품은 상품을 받은 날부터 7일 안에 취소할 수 있고, 판매자는 대금을 받은 방법과 같은 방법으로 3영업일 안에 환불합니다."),
        ("p", "다음의 경우에는 상품에 하자가 있는 것으로 보아 수령일부터 3개월(또는 알게 된 날부터 30일) 안에 교환·환불을 요청할 수 있습니다: 파일이 열리지 않거나 실행되지 않는 경우, 설명과 다른 내용이 담긴 경우, 결제한 패키지의 구성이 빠진 경우."),
        ("note", '취소·환불 요청은 <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a>으로 주문 번호(또는 주문 시 사용한 이메일)와 사유를 보내 주세요. 영업일 기준 1일 안에 회신합니다.'),
        ("h2", "7. 프로그램의 사용 범위와 책임"),
        ("ul", [
            "설치형 프로그램은 구매한 이용자가 자기 업무에 사용하는 것을 목적으로 하며, 재판매·재배포·역설계할 수 없습니다.",
            "주식·코인·스포츠 분석 도구는 백테스트와 계산을 돕는 도구일 뿐 투자 자문이나 수익 보장이 아닙니다.",
            "외부 사이트(플랫폼·공공데이터·거래소)의 정책 변경이나 접속 차단으로 프로그램 일부 기능이 달라질 수 있으며, 판매자는 그 사실을 알리고 가능한 범위에서 수정·안내합니다.",
        ]),
        ("h2", "8. 개인정보"),
        ("p", '주문과 결제 과정에서 필요한 최소한의 정보(이름, 이메일, 연락처, 사업자등록번호, 배송·전달 정보)만 받습니다. 카드번호와 계좌 비밀번호는 받지 않습니다. 자세한 처리 기준은 <a href="/privacy.html">개인정보처리방침</a>에 있습니다.'),
        ("h2", "9. 분쟁 해결"),
        ("ul", [
            "분쟁이 생기면 먼저 판매자 고객센터로 알려 주시면 성실히 협의합니다.",
            "협의가 되지 않을 때는 한국소비자원(1372), 전자거래분쟁조정위원회, 공정거래위원회의 조정을 신청할 수 있습니다.",
            "이 약관은 대한민국 법령을 따르며, 관할 법원은 민사소송법이 정하는 법원으로 합니다.",
        ]),
        ("h2", "10. 약관의 변경"),
        ("p", "약관이 바뀌면 이 페이지에 시행일과 함께 게시합니다. 이미 성립한 계약에는 계약 당시의 약관이 적용됩니다."),
        ("h2", "11. 웹진 콘텐츠와 무료 도구의 이용"),
        ("ul", [
            "사이트의 기사·도표·이미지·무료 도구는 편집실이 직접 작성·제작한 것이며 저작권법과 관련 법령의 보호를 받습니다. 출처를 밝히는 범위의 인용은 허용되지만, 사전 허락 없는 무단 전재·재배포·상업적 이용은 금합니다.",
            "기사와 무료 도구의 정보는 공개 자료와 당사자 진술을 바탕으로 한 참고 자료이며, 투자·법률·의료 등 최종 의사결정의 근거로 사용할 수 없습니다. 시황·환율·지수 수치는 지연되거나 오류가 있을 수 있고, 투자 자문이나 수익 보장이 아닙니다.",
            "제보·문의 양식에 허위 사실이나 타인의 권리를 침해하는 내용을 입력해서는 안 되며, 제보 내용의 정확성에 대한 책임은 제보자에게 있습니다.",
            "기사에 오류가 확인되면 편집 원칙에 따라 정정하고 기사 하단에 정정 이력을 남깁니다. 정정·반론 요청은 contact@insightbriefnews.com으로 받습니다.",
            "광고·협찬 콘텐츠는 ‘광고’ 또는 ‘협찬’으로 표시하며, 제휴 링크는 제휴 마케팅 고지에 따라 표시합니다. 광고 내용과 거래 책임은 광고주에게 있습니다.",
        ]),
    ],
    "note": '이 사이트는 인터넷신문 등록 언론사가 아닌 독립 리서치 미디어입니다. 기사와 사진의 무단 전재·재배포를 금합니다. 문의: <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a>',
    "biz": '<b>제이엔케이코리아</b> · 대표 김정수 · 사업자등록번호 206-23-26271 · 통신판매업신고 제2026-서울금천-2559호<br>\n      서울특별시 금천구 디지털로10길 37, 아스크타워 16층 1632호(가산동) · 고객센터 <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> · <a href="tel:+821093818621">010-9381-8621</a>',
}

C["en"] = {
    "intro": "These terms set out the conditions for using the articles, charts and free tools of INSIGHT BRIEF (insightbriefnews.com, the “Site”) and the products and services that JNK Korea (the “Seller”) sells directly in the INSIGHT BRIEF Store (the “Store”), together with the rights and obligations between users, the Site and the Seller. Products sold by external sellers who join the Store are governed by those sellers’ own terms. If you do not agree to these terms, you may not use the Site’s paid services.",
    "blocks": [
        ("h2", "1. Seller information"),
        ("table", [
            ("Company", "JNK Korea"),
            ("Representative", "Kim Jeong-su"),
            ("Business registration number", "206-23-26271"),
            ("Mail-order sales registration", "No. 2026-Seoul Geumcheon-2559"),
            ("Address", "Askeu Tower 16F, 1632, 37 Digital-ro 10-gil, Geumcheon-gu, Seoul (Gasan-dong)"),
            ("Customer service", '<a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> · <a href="tel:+821093818621">+82 10-9381-8621</a> (Mon–Fri 10:00–18:00 KST)'),
        ]),
        ("h2", "2. Types of products"),
        ("ul", [
            "<strong>Products sold directly</strong> — installable programs, e-books (PDF), music licences and report or diagnosis services that the Seller makes and supports. The Seller is the party to payment, delivery and refunds.",
            "<strong>Kmong listings</strong> — products paid for on Kmong (kmong.com). Kmong is the party to payment, delivery and refunds, and these terms do not apply.",
            "<strong>External seller products</strong> — products sold by approved sellers through their own payment methods. The Store only introduces them and links to the place of sale; it is not a party to payment, and payment, delivery and refunds follow that seller’s terms.",
        ]),
        ("h2", "3. Orders and formation of a contract"),
        ("ul", [
            "When a user sends an order form, the Seller replies within one business day with the payment method, amount and delivery schedule. A contract is formed when that reply and payment confirmation are complete.",
            "If the ordered content differs from the actual product, or stock or production schedules make delivery difficult, the Seller may tell the user before payment and cancel the order.",
            "Business buyers who need a tax invoice can enter their business registration number and contact person in the order form; the invoice is issued after payment.",
        ]),
        ("h2", "4. Payment methods"),
        ("p", "Products sold directly can be paid for by credit or debit card, bank transfer, Naver Pay, Kakao Pay or Toss Pay. Payment takes place in the payment page of the electronic payment agency (PG); the Seller does not receive or store card numbers or bank account passwords."),
        ("p", "Limits and fees for each payment method follow the policies of the card issuer and the simple-payment provider. Displayed prices include VAT."),
        ("h2", "5. Delivery of products"),
        ("ul", [
            "<strong>Installable programs</strong> — installation files, guides and installation support are sent by email within 1–7 business days of payment confirmation. Depending on the package, one remote support session is included.",
            "<strong>E-books and reports (PDF)</strong> — sent as a download link immediately or within 2–3 business days of payment confirmation.",
            "<strong>Music licences</strong> — the audio file and a licence confirmation are provided within 2–4 business days of payment confirmation.",
            "<strong>Diagnosis and agency services</strong> — results are delivered within the period stated on the product page (e.g. 5–7 business days).",
        ]),
        ("p", "If a product is not received after the stated period, the user may ask the Seller to perform or cancel the contract and obtain a refund."),
        ("h2", "6. Withdrawal and refunds"),
        ("p", "Under Article 17 of the Korean E-Commerce Act, a user may withdraw within 7 days of receiving a product. However, under Article 17(2) of the same Act, withdrawal is restricted for the following products, and the Seller informs the user beforehand and obtains consent."),
        ("ul", [
            "<strong>Digital content provided immediately</strong> (music files supplied with a licence confirmation, PDFs downloaded immediately on payment) — withdrawal is restricted once provision has begun. Cancellation is possible before the file is received.",
            "<strong>Custom-made products whose production begins at the user’s request</strong> (custom jingles, custom text packs, custom setting sheets, etc.) — withdrawal is restricted once production begins.",
            "<strong>Programs whose content is confirmed by installation or execution</strong> — withdrawal is restricted after the installation file is downloaded and run. Cancellation is possible before installation or execution.",
        ]),
        ("p", "Products not falling under these restrictions may be cancelled within 7 days of receipt, and the Seller refunds within 3 business days by the same method used for payment."),
        ("p", "In the following cases the product is treated as defective, and exchange or refund may be requested within 3 months of receipt (or 30 days from when the user learned of it): the file does not open or run, the content differs from the description, or part of the purchased package is missing."),
        ("note", 'For cancellations or refunds, email <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> with your order number (or the email used to order) and the reason. We reply within one business day.'),
        ("h2", "7. Scope of program use and liability"),
        ("ul", [
            "Installable programs are licensed for the buying user’s own work; they may not be resold, redistributed or reverse-engineered.",
            "Stock, crypto and sports analysis tools only help with back-testing and calculation; they are not investment advice or a guarantee of profit.",
            "Policies or access blocks of external sites (platforms, public data, exchanges) may change some functions; the Seller will give notice and fix or explain them as far as possible.",
        ]),
        ("h2", "8. Privacy"),
        ("p", 'Only the minimum information needed for orders and payment (name, email, contact, business registration number, delivery details) is collected. Card numbers and bank account passwords are not collected. Our handling practices are set out in the <a href="/en/privacy.html">Privacy Policy</a>.'),
        ("h2", "9. Dispute resolution"),
        ("ul", [
            "If a dispute arises, tell the Seller’s customer service first; we will discuss it in good faith.",
            "If no agreement is reached, you may apply for mediation to the Korea Consumer Agency (1372), the Electronic Commerce Mediation Committee or the Fair Trade Commission.",
            "These terms are governed by the laws of the Republic of Korea, and jurisdiction lies with the court designated by the Civil Procedure Act.",
        ]),
        ("h2", "10. Changes to the terms"),
        ("p", "Changes to these terms are posted on this page with the effective date. Contracts already formed are governed by the terms in force at the time of the contract."),
        ("h2", "11. Use of newsroom content and free tools"),
        ("ul", [
            "Articles, charts, images and free tools on the Site are written and produced by the editorial desk and are protected by copyright law and related laws. Quotation with attribution is permitted; unauthorised reproduction, redistribution or commercial use without prior permission is prohibited.",
            "Articles and free tools are reference material based on public data and statements by the parties concerned, and may not be used as the basis for final decisions such as investment, legal or medical decisions. Market, exchange-rate and index figures may be delayed or contain errors, and are not investment advice or a guarantee of returns.",
            "Users must not enter false information or content that infringes the rights of others in tip or contact forms; responsibility for the accuracy of a tip rests with the person who submitted it.",
            "If an error in an article is confirmed, it is corrected according to our editorial policy and a correction record is kept at the foot of the article. Requests for correction or a response can be sent to contact@insightbriefnews.com.",
            "Advertisement and sponsored content are labelled “Advertisement” or “Sponsored”, and affiliate links are disclosed in the Affiliate Disclosure. Responsibility for the content of an advertisement and any transaction rests with the advertiser.",
        ]),
    ],
    "note": 'This site is an independent research media outlet, not a registered Korean internet newspaper. Reproduction or redistribution of articles and photographs without permission is prohibited. Contact: <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a>',
    "biz": '<b>JNK Korea</b> · Representative Kim Jeong-su · Business registration number 206-23-26271 · Mail-order sales registration No. 2026-Seoul Geumcheon-2559<br>\n      Askeu Tower 16F, 1632, 37 Digital-ro 10-gil, Geumcheon-gu, Seoul (Gasan-dong) · Customer service <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> · <a href="tel:+821093818621">+82 10-9381-8621</a>',
}

C["zh"] = {
    "intro": "本条款规定 INSIGHT BRIEF（insightbriefnews.com，以下简称“本站”）的报道、图表与免费工具，以及 JNK Korea（以下简称“销售方”）在 INSIGHT BRIEF 商店（以下简称“商店”）直接销售的商品·服务的使用条件，以及用户与本站、销售方之间的权利和义务。外部销售者入驻销售的商品适用其销售者的条款。如不同意本条款，将无法使用本站的付费服务。",
    "blocks": [
        ("h2", "1. 销售方信息"),
        ("table", [
            ("商号", "JNK Korea"),
            ("代表", "金正洙"),
            ("营业执照号", "206-23-26271"),
            ("通信销售业申报", "第2026-首尔衿川-2559号"),
            ("营业地址", "首尔特别市衿川区数码路10街37号 Askeu Tower 16层1632室（加山洞）"),
            ("客服中心", '<a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> · <a href="tel:+821093818621">+82 10-9381-8621</a>（周一至周五 10:00–18:00 韩国时间）'),
        ]),
        ("h2", "2. 商品分类"),
        ("ul", [
            "<strong>自营商品</strong> — 销售方自行开发并支持的安装型程序、电子书（PDF）、音频授权、报告·诊断服务。支付、交付和退款的当事方为销售方。",
            "<strong>Kmong 入驻商品</strong> — 在 Kmong（kmong.com）支付的商品。支付、交付和退款的当事方为 Kmong，本条款不适用。",
            "<strong>外部销售者商品</strong> — 经批准的销售者以自有支付方式销售的商品。商店仅介绍商品并链接到销售处，不是支付当事方；支付、交付和退款遵循该销售者的条款。",
        ]),
        ("h2", "3. 订单与合同的成立"),
        ("ul", [
            "用户发送订单表后，销售方在1个工作日内回复支付方式、金额和交付日程。回复与支付确认完成时合同成立。",
            "订单内容与实际商品不符，或库存·制作日程导致难以提供时，销售方可在支付前告知并取消订单。",
            "需要开具税务发票的企业购买，请在订单表中填写营业执照号和经办人联系方式，支付后开具。",
        ]),
        ("h2", "4. 支付方式"),
        ("p", "自营商品可使用信用卡·借记卡、银行转账、Naver Pay、Kakao Pay、Toss Pay 支付。支付在电子支付代行机构（PG）的支付窗口进行，销售方不收取也不保存用户的卡号和账户密码。"),
        ("p", "各支付方式的限额·手续费遵循发卡公司和简便支付公司的政策。标示价格含增值税。"),
        ("h2", "5. 商品的提供"),
        ("ul", [
            "<strong>安装型程序</strong> — 支付确认后1–7个工作日内通过电子邮件发送安装文件、指南和安装支持。视套餐包含远程支持1次。",
            "<strong>电子书·报告（PDF）</strong> — 支付确认后立即或在2–3个工作日内提供下载链接。",
            "<strong>音频授权</strong> — 支付确认后2–4个工作日内提供音频文件和使用许可确认书。",
            "<strong>诊断·代办服务</strong> — 在商品页面所载期间（如5–7个工作日）内提供结果。",
        ]),
        ("p", "超过提供期间仍未收到商品的，用户可要求销售方履行，或解除合同并获得退款。"),
        ("h2", "6. 撤回申请与退款"),
        ("p", "根据韩国《电子商务法》第17条，用户可在收到商品之日起7日内提出撤回申请。但根据同法第17条第2款，以下商品的撤回受到限制，销售方会在订购前告知并取得同意。"),
        ("ul", [
            "<strong>立即提供的数字内容</strong>（附带使用许可确认书的音频文件、支付后立即下载的 PDF）—— 提供开始后撤回受限。在收到文件前可以取消。",
            "<strong>应使用者要求开始制作的定制商品</strong>（定制 Logo 曲、定制文句包、定制设置表等）—— 制作开始后撤回受限。",
            "<strong>通过安装·运行确认内容的程序</strong>—— 下载并运行安装文件后撤回受限。安装前·运行前可以取消。",
        ]),
        ("p", "不属于上述限制的商品，可在收到商品之日起7日内取消，销售方在3个工作日内按原支付方式退款。"),
        ("p", "下列情形视为商品存在瑕疵，可在收到之日起3个月内（或自得知之日起30日内）申请更换·退款：文件无法打开或运行、内容与说明不符、所购套餐的构成有缺失。"),
        ("note", '取消·退款申请请发送邮件至 <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a>，注明订单号（或下单时使用的邮箱）和事由。我们将在1个工作日内回复。'),
        ("h2", "7. 程序的使用范围与责任"),
        ("ul", [
            "安装型程序供购买者用于自身业务，不得转售、再分发或反向工程。",
            "股票·加密货币·体育分析工具仅辅助回测与计算，不构成投资建议或收益保证。",
            "外部网站（平台·公共数据·交易所）的政策变更或访问限制可能改变程序的某些功能，销售方将告知并在可能范围内修正·说明。",
        ]),
        ("h2", "8. 个人信息"),
        ("p", '仅收集订单与支付所需的最少信息（姓名、邮箱、联系方式、营业执照号、交付信息）。不收集卡号和账户密码。详细处理标准见 <a href="/zh/privacy.html">隐私政策</a>。'),
        ("h2", "9. 争议解决"),
        ("ul", [
            "发生争议时，请先联系销售方客服中心，我们将真诚协商。",
            "协商不成时，可向韩国消费者院（1372）、电子交易纠纷调解委员会、公平交易委员会申请调解。",
            "本条款遵循韩国法令，管辖法院为《民事诉讼法》规定的法院。",
        ]),
        ("h2", "10. 条款的变更"),
        ("p", "条款变更时将在本页面连同生效日期一并公布。已成立的合同适用合同成立时的条款。"),
        ("h2", "11. 报道内容与免费工具的使用"),
        ("ul", [
            "本站的报道、图表、图片与免费工具由编辑部直接撰写·制作，受著作权法及相关法令保护。允许标明出处的引用，但未经事先许可的擅自转载·再分发·商业使用被禁止。",
            "报道与免费工具的信息是基于公开资料和当事方陈述的参考资料，不能作为投资、法律、医疗等最终决策的依据。行情·汇率·指数数值可能延迟或有误，不构成投资建议或收益保证。",
            "不得在线索·咨询表单中输入虚假信息或侵害他人权益的内容；线索内容的准确性由提供者负责。",
            "报道中确认有误时，按编辑原则更正，并在报道末尾保留更正记录。更正·反驳请求请发送至 contact@insightbriefnews.com。",
            "广告·赞助内容标注“广告”或“赞助”，推广链接按联盟营销披露进行标注。广告内容及交易责任由广告主承担。",
        ]),
    ],
    "note": '本站是未经韩国互联网报纸登记的独立研究媒体。禁止擅自转载·再分发报道与照片。联系：<a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a>',
    "biz": '<b>JNK Korea</b> · 代表 金正洙 · 营业执照号 206-23-26271 · 通信销售业申报 第2026-首尔衿川-2559号<br>\n      首尔特别市衿川区数码路10街37号 Askeu Tower 16层1632室（加山洞） · 客服中心 <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> · <a href="tel:+821093818621">+82 10-9381-8621</a>',
}

C["ja"] = {
    "intro": "本規約は、INSIGHT BRIEF（insightbriefnews.com、以下「本サイト」）の記事・図表・無料ツール、および INSIGHT BRIEF ストア（以下「ストア」）で JNK Korea（以下「販売者」）が直接販売する商品・サービスの利用条件、ならびに利用者と本サイト・販売者との間の権利義務を定めます。外部販売者が出品する商品には、その販売者の規約が適用されます。本規約に同意されない場合、本サイトの有料サービスはご利用いただけません。",
    "blocks": [
        ("h2", "1. 販売者情報"),
        ("table", [
            ("商号", "JNK Korea"),
            ("代表者", "キム・ジョンス"),
            ("事業者登録番号", "206-23-26271"),
            ("通信販売業届出", "第2026-ソウル衿川-2559号"),
            ("事業所住所", "ソウル特別市衿川区デジタル路10ギル37、Askeu Tower 16階1632号（加山洞）"),
            ("カスタマーセンター", '<a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> · <a href="tel:+821093818621">+82 10-9381-8621</a>（月〜金 10:00〜18:00 韓国時間）'),
        ]),
        ("h2", "2. 商品の区分"),
        ("ul", [
            "<strong>自社販売商品</strong> — 販売者が自ら制作しサポートするインストール型プログラム、電子書籍（PDF）、音源ライセンス、レポート・診断サービス。決済・配送・返金の当事者は販売者です。",
            "<strong>Kmong 出品商品</strong> — Kmong（kmong.com）で決済される商品。決済・配送・返金の当事者は Kmong であり、本規約は適用されません。",
            "<strong>外部販売者商品</strong> — 承認された販売者が自らの決済手段で販売する商品。ストアは商品を紹介して販売先へリンクするのみで決済の当事者ではなく、決済・配送・返金は当該販売者の規約に従います。",
        ]),
        ("h2", "3. 注文と契約の成立"),
        ("ul", [
            "利用者が注文フォームを送ると、販売者は1営業日以内に決済方法・金額・納品日程を返信します。返信と決済確認が完了した時点で契約が成立します。",
            "注文内容と実際の商品が異なる場合、または在庫・制作日程の都合で提供が難しい場合、販売者は決済前にそれを伝えて注文を取り消すことができます。",
            "適格請求書が必要な事業者購入は、注文フォームに事業者登録番号と担当者の連絡先をご記入ください。決済後に発行します。",
        ]),
        ("h2", "4. 決済手段"),
        ("p", "自社販売商品は、クレジット・デビットカード、口座振替、Naver Pay、Kakao Pay、Toss Pay で決済できます。決済は電子決済代行会社（PG）の決済画面で行われ、販売者は利用者のカード番号・口座パスワードを受け取らず、保存しません。"),
        ("p", "決済手段ごとの上限・手数料はカード会社とカンタン決済事業者の方針に従います。表示価格には付加価値税が含まれています。"),
        ("h2", "5. 商品の提供"),
        ("ul", [
            "<strong>インストール型プログラム</strong> — 決済確認後1〜7営業日以内にインストールファイル・ガイド・インストールサポートをメールでお送りします。パッケージによりリモートサポート1回が含まれます。",
            "<strong>電子書籍・レポート（PDF）</strong> — 決済確認後すぐ、または2〜3営業日以内にダウンロードリンクで提供します。",
            "<strong>音源ライセンス</strong> — 決済確認後2〜4営業日以内に音源ファイルと利用許諾確認書を提供します。",
            "<strong>診断・代行サービス</strong> — 商品ページに記載された期間（例：5〜7営業日）内に成果物を提供します。",
        ]),
        ("p", "提供期間を過ぎても商品を受け取れない場合、利用者は販売者に履行を求め、または契約を取り消して代金の返還を求めることができます。"),
        ("h2", "6. 申込撤回と返金"),
        ("p", "利用者は韓国電子商取引法第17条に基づき、商品を受け取った日から7日以内に申込を撤回できます。ただし同法第17条第2項により、次の商品は撤回が制限され、販売者は注文前にそれを告知し同意を得ます。"),
        ("ul", [
            "<strong>即時に提供されるデジタルコンテンツ</strong>（利用許諾確認書が付く音源ファイル、決済後すぐにダウンロードされる PDF）— 提供が始まると撤回が制限されます。ファイルを受け取る前は取り消せます。",
            "<strong>利用者の依頼で制作が始まった受注制作商品</strong>（カスタムロゴソング・カスタム文句パック・カスタム設定シートなど）— 制作が始まると撤回が制限されます。",
            "<strong>インストール・実行で内容が確認されるプログラム</strong> — インストールファイルをダウンロードして実行した後は撤回が制限されます。インストール前・実行前は取り消せます。",
        ]),
        ("p", "上記の制限に該当しない商品は、受け取った日から7日以内に取り消すことができ、販売者は代金を受け取った方法と同じ方法で3営業日以内に返金します。"),
        ("p", "次の場合は商品に瑕疵があるものとみなし、受領日から3か月以内（または知った日から30日以内）に交換・返金を請求できます：ファイルが開かない・実行されない場合、説明と異なる内容が含まれる場合、購入したパッケージの構成が欠けている場合。"),
        ("note", '取り消し・返金の請求は <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> まで、注文番号（または注文時のメールアドレス）と理由をお送りください。1営業日以内に返信します。'),
        ("h2", "7. プログラムの利用範囲と責任"),
        ("ul", [
            "インストール型プログラムは購入した利用者が自らの業務に使うことを目的とし、転売・再配布・リバースエンジニアリングはできません。",
            "株式・暗号資産・スポーツ分析ツールはバックテストと計算を助けるツールであり、投資助言や収益保証ではありません。",
            "外部サイト（プラットフォーム・公共データ・取引所）の方針変更や接続遮断により、プログラムの一部機能が変わることがあります。販売者はその旨を伝え、可能な範囲で修正・案内します。",
        ]),
        ("h2", "8. 個人情報"),
        ("p", '注文・決済に必要な最小限の情報（氏名、メール、連絡先、事業者登録番号、納品情報）のみを受け取ります。カード番号と口座パスワードは受け取りません。詳しい取扱基準は<a href="/ja/privacy.html">プライバシーポリシー</a>に記載しています。'),
        ("h2", "9. 紛争の解決"),
        ("ul", [
            "紛争が生じた場合は、まず販売者のカスタマーセンターへご連絡ください。誠実に協議します。",
            "協議で解決しない場合は、韓国消費者院（1372）、電子取引紛争調停委員会、公正取引委員会に調停を申請できます。",
            "本規約は大韓民国の法令に従い、管轄裁判所は民事訴訟法が定める裁判所とします。",
        ]),
        ("h2", "10. 規約の変更"),
        ("p", "規約が変わる場合は本ページに施行日とともに掲載します。すでに成立した契約には、契約時の規約が適用されます。"),
        ("h2", "11. 記事コンテンツと無料ツールの利用"),
        ("ul", [
            "本サイトの記事・図表・画像・無料ツールは編集室が自ら執筆・制作したもので、著作権法および関連法令の保護を受けます。出所を明示する範囲の引用は認めますが、事前の許諾のない無断転載・再配布・商業利用は禁じます。",
            "記事と無料ツールの情報は公開資料と当事者の発言に基づく参考資料であり、投資・法律・医療などの最終的な意思決定の根拠には使えません。市況・為替・指数の数値は遅延したり誤りを含む場合があり、投資助言や収益保証ではありません。",
            "情報提供・お問い合わせフォームに虚偽の事実や他者の権利を侵害する内容を入力してはなりません。情報の正確性の責任は提供者にあります。",
            "記事に誤りが確認された場合は編集方針に従って訂正し、記事末尾に訂正履歴を残します。訂正・反論の依頼は contact@insightbriefnews.com で受け付けます。",
            "広告・スポンサーコンテンツは「広告」または「スポンサー」と表示し、アフィリエイトリンクはアフィリエイト開示に従って表示します。広告の内容と取引の責任は広告主にあります。",
        ]),
    ],
    "note": '本サイトは韓国のインターネット新聞登録媒体ではない独立系リサーチメディアです。記事と写真の無断転載・再配布を禁じます。お問い合わせ：<a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a>',
    "biz": '<b>JNK Korea</b> · 代表 キム・ジョンス · 事業者登録番号 206-23-26271 · 通信販売業届出 第2026-ソウル衿川-2559号<br>\n      ソウル特別市衿川区デジタル路10ギル37、Askeu Tower 16階1632号（加山洞） · カスタマーセンター <a href="mailto:contact@insightbriefnews.com">contact@insightbriefnews.com</a> · <a href="tel:+821093818621">+82 10-9381-8621</a>',
}

VENDORS = """<!-- IB:VENDORS -->
<script src="%(pfx)sassets/js/today-date.js?v=20261215a" defer></script>
<!-- Google Analytics 4 (insightbriefnews.com web stream) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-GXYJ52M3GC"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","G-GXYJ52M3GC");</script>
<script src="https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js" defer></script>
<script src="%(pfx)sassets/js/vendors.js?v=20261126a" defer></script>
<link rel="stylesheet" href="%(pfx)sassets/css/widgets.css?v=20261126a">
<link rel="stylesheet" href="%(pfx)sassets/css/chat.css?v=20261217c">
<!-- /IB:VENDORS -->"""


def style_block():
    src = open(os.path.join(ROOT, "privacy.html"), encoding="utf-8").read()
    m = re.search(r"<style>.*?</style>", src, re.S)
    if not m:
        raise SystemExit("privacy.html 에서 <style> 블록을 찾지 못했습니다.")
    css = m.group(0)
    extra = (
        "  table{border-collapse:collapse;width:100%;margin:12px 0;font-size:14px}\n"
        "  th,td{border:1px solid var(--rule);padding:8px 10px;text-align:left;vertical-align:top}\n"
        "  th{background:var(--paper-2);font-weight:600;white-space:nowrap}\n"
        "  footer.site .biz{width:100%;border-top:1px solid var(--rule);margin-top:14px;padding-top:12px;font-size:11.5px;line-height:1.7;opacity:.9}\n"
        "  footer.site .biz b{color:var(--ink-3)}\n"
    )
    return css.replace("</style>", extra + "</style>")


def build_page(code):
    L = LANGS[code]
    c = C[code]
    prefix = "/" + L["dir"] if L["dir"] else "/"
    url = BASE + prefix + "terms.html"
    pfx = "../" * len(L["dir"].rstrip("/").split("/")) if L["dir"] else ""

    nav = "".join('<a href="%s%s"%s>%s</a>' % (
        prefix, p, ' aria-current="page"' if p == "terms.html" else "", t) for p, t in L["nav"])
    lang_links = []
    for other in ("ko", "en", "zh", "ja"):
        o = LANGS[other]
        op = "/" + o["dir"] if o["dir"] else "/"
        cls = ' class="is-on" aria-current="true"' if other == code else ""
        hreflang = {"ko": "ko", "en": "en", "zh": "zh-Hans", "ja": "ja"}[other]
        label = {"ko": "KO", "en": "EN", "zh": "CN", "ja": "JP"}[other]
        lang_links.append('<a href="%s%s" hreflang="%s" lang="%s"%s>%s</a>' % (
            op, "terms.html", hreflang, hreflang, cls, label))
    alts = []
    for other in ("ko", "en", "zh", "ja"):
        o = LANGS[other]
        op = "/" + o["dir"] if o["dir"] else "/"
        alts.append('<link rel="alternate" hreflang="%s" href="%s%s%s.html">' % (
            {"ko": "ko", "en": "en", "zh": "zh-Hans", "ja": "ja"}[other], BASE, op, "terms"))
    alts.append('<link rel="alternate" hreflang="x-default" href="%s/terms.html">' % BASE)

    body = ['<h1>%s</h1>' % L["h1"], '<p class="sub">%s</p>' % L["sub"], "<p>%s</p>" % c["intro"]]
    for kind, val in c["blocks"]:
        if kind == "h2":
            body.append("<h2>%s</h2>" % val)
        elif kind == "p":
            body.append("<p>%s</p>" % val)
        elif kind == "ul":
            body.append("<ul>" + "".join("<li>%s</li>" % x for x in val) + "</ul>")
        elif kind == "note":
            body.append('<div class="note">%s</div>' % val)
        elif kind == "table":
            rows = "".join("<tr><th>%s</th><td>%s</td></tr>" % (k, v) for k, v in val)
            body.append("<table>\n      %s\n    </table>" % rows)
    foot = "".join('<a href="%s%s">%s</a>' % (prefix, p, t) for p, t in L["foot"])

    html = """<!DOCTYPE html>
<html lang="%(htmlLang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="max-image-preview:large">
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
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" type="image/png" sizes="32x32" href="%(pfx)sassets/img/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="%(pfx)sassets/img/favicon-16x16.png">
<link rel="icon" type="image/png" sizes="192x192" href="%(pfx)sassets/img/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="%(pfx)sassets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600;700;900&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
%(css)s
%(vendors)s
</head>
<body data-page="terms">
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
    <div class="biz">
      %(biz)s
    </div>
  </div>
</footer>
<!-- IB:CHAT-FLOAT -->
<script src="%(pfx)sassets/js/chat-float.js?v=20261217c" defer></script>
<!-- /IB:CHAT-FLOAT -->
</body>
</html>
""" % {
        "htmlLang": L["htmlLang"], "title": L["title"], "desc": L["desc"], "url": url,
        "ogLocale": L["ogLocale"], "base": BASE, "alts": "\n".join(alts), "css": style_block(),
        "vendors": VENDORS % {"pfx": pfx},
        "prefix": prefix, "h1": L["h1"], "nav": nav, "langs": "".join(lang_links),
        "body": "\n    ".join(body), "foot": foot, "biz": c["biz"], "pfx": pfx,
    }
    path = os.path.join(ROOT, L["dir"], "terms.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path


def build():
    out = []
    for code in ("ko", "en", "zh", "ja"):
        out.append(build_page(code))
    return out


if __name__ == "__main__":
    for p in build():
        print("  " + os.path.relpath(p, ROOT))
