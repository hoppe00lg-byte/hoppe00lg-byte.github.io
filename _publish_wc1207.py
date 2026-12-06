#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 주간 원자재 시황 기사 발행 (한국어 단독)."""
import json, os, sys, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build, build_archive_pages, build_sitemap_page, structured_data, i18n_pages

AID = "weekly-commodities-2026-12-07"
DATE = "2026-12-07"

body = open(os.path.join(ROOT, "_wc1207_body.md"), encoding="utf-8").read().rstrip() + "\n"

entry = {
    "id": AID,
    "category": "trade",
    "title": "가동률 63.7%·프로판 730달러가 PP를 6.8% 올렸다 — 다운스트림은 42.9%에 멈췄다",
    "deck": "12월 첫 주 원자재는 공급이 가격을 올리고 수요가 따라오지 못했다. 브렌트는 만기 롤오버 때문에 같은 주에 +0.9%와 −4%가 함께 나왔고, 금 3.9%·은 6.2%는 안전자산으로 갔다. 원·달러 1.6% 하락은 달러로 원료를 사는 쪽에 숨통이다.",
    "date": DATE,
    "sample": False,
    "author": "인사이트 브리프 편집실",
    "authorRole": "무역·원자재팀",
    "publishedAt": "2026-12-07T07:30:00+09:00",
    "updatedAt": "2026-12-07T07:30:00+09:00",
    "readMinutes": 8,
    "tags": ["원자재시황", "주간리포트", "PP", "프로판", "폴리카보네이트", "BPA", "나프타", "브렌트유", "구리", "양산프리미엄", "재생원자재", "원달러"],
    "views": 0,
    "featured": False,
    "locales": ["ko"],
    "lang": "ko",
    "cover": {"label": "WEEKLY MARKET 06", "word": "SUPPLY"},
    "coverImage": f"assets/img/articles/{AID}.jpg",
    "summary": [
        "중국 PP 현물은 9,566.67→10,216.67위안(6.8%) 올랐다. 가동률 63.70%(−0.56%p), 주간 생산 67.44만 톤(−15.8%), 상업 재고 63.63만 톤(−7.53%)으로 감산이 만든 상승이고, 다운스트림 가동률은 42.9%, 프로판 CP는 730달러, PDH 마진은 톤당 1,946위안 적자다.",
        "브렌트 2월물은 90.84→91.63달러(+0.9%)지만 1월물에서 이어 붙이면 4.0% 하락이다. EIA 원유 재고 +330만 배럴, 11월 고용 −6,000명, 파키스탄 중재 제안, IEA 4분기 공급 과잉 170만 b/d가 겹쳤다. 나프타 CFR Japan은 811.75달러(−1.9%)다.",
        "PC는 13,683.33위안(−0.48%)으로 버텼고 BPA −4.4%가 원가를 낮췄다. LME 구리 현물 −1.67%, 양산 프리미엄 405달러, SHFE 재고 −15.4%. 금 3,794.92달러(+3.9%), 은 46.313달러(+6.2%), 원·달러 1,321.00원(−1.6%), 재생 PP 펠렛 783.9원·PE 펠렛 983.9원이다.",
    ],
    "body": body,
    "sources": [
        {"name": "브렌트 2월물 91.63달러·주간 +0.87%(같은 계약 기준)",
         "url": "https://www.morningstar.com/news/dow-jones/202612046396/front-month-ice-brent-crude-rose-087-this-week-to-settle-at-9163-data-talk",
         "note": "Dow Jones Market Data, 2026-12-04 · 2월물 11/27 90.84 → 12/4 91.63달러, 1월물 11/27 95.44달러"},
        {"name": "유가 마감 — 브렌트 91.63·WTI 83.15, 주간 브렌트 약 4% 하락",
         "url": "https://www.cnbc.com/2026/12/04/oil-prices-brent-wti.html",
         "note": "Reuters/CNBC, 2026-12-04 · 연속 근월물 기준 주간 −4%, 미국 원유·연료 재고 증가"},
        {"name": "2027년 공급 과잉과 유가 전망",
         "url": "https://www.rigzone.com/news/wire/oil_ends_week_lower_amid_market_slump-04-dec-2026-185247-article/",
         "note": "Bloomberg/Rigzone, 2026-12-04 · 2027년 공급 과잉 기대, 위험자산 매도"},
        {"name": "EIA 주간 석유재고(11/27 주간) — 원유 +330만 배럴",
         "url": "https://www.hydrocarbonprocessing.com/news/2026/12/us-crude-fuel-inventories-rise-on-strong-production-and-refining-activity/",
         "note": "EIA, 2026-12-03 발표 · 원유 4억2,220만 배럴, 정제가동률 97.8%, 생산 사상 최대"},
        {"name": "미국 11월 비농업 고용 −6,000명·실업률 4.0%",
         "url": "https://www.coindesk.com/ko/markets/2026/12/04/u-s-lost-6-000-jobs-in-november-even-as-unemployment-rate-dropped-to-4",
         "note": "BLS, 2026-12-04 · 예상 +9만 명, 9~10월 합계 7만8,000명 하향"},
        {"name": "파키스탄, 이란·미국 중재 재제안",
         "url": "https://www.arabnews.com/middle-east/pakistan-offers-to-host-fresh-us-iran-peace-talks-in-islamabad-3015222",
         "note": "Arab News, 2026-12-04 · 샤리프 총리, 이슬라마바드 회담 제안"},
        {"name": "IEA 4분기 공급 과잉 — 수요보다 하루 170만 배럴",
         "url": "https://www.spglobal.com/energy/en/news-research/latest-news/crude-oil/111326-world-oil-market-set-for-q4-surplus-as-gulf-supply-rebounds-iea",
         "note": "S&P Global/IEA, 2026-11-13 · 4분기 공급 1억500만 b/d, 수요 1억230만 b/d"},
        {"name": "맥쿼리 '2027년 건강한 공급 과잉'·브렌트 평균 78달러",
         "url": "https://www.ttnews.com/articles/surplus-oil-expected-2027",
         "note": "Bloomberg, 2026-12-04 · 피터 테일러 노트"},
        {"name": "나프타 CFR Japan 811.75달러(12/4 평가)",
         "url": "https://commodityscope.com/markets/naphtha-japan-cfr",
         "note": "CommodityScope, 2026-12-04 · 11/27 827.25 → 12/4 811.75(−1.9%), 12/3 839.75"},
        {"name": "아시아 나프타 주간 — MOPJ 839.75달러, 한국 12월 물량 확보",
         "url": "https://www.spartacommodities.com/market-outlook/asia-gasoline-recovery-naphtha-premiums-slip/",
         "note": "Sparta Commodities, 2026-12-04 · 12월 물량 100%, 1월 80% 이상 확보, 현물 프리미엄 4주 연속 축소"},
        {"name": "중국 PP 주간 9,483.33→10,216.67위안(+7.73%)",
         "url": "https://www.sunsirs.com/uk/sectors-15.html",
         "note": "SunSirs, 2026-12-04 · 주간 표(11/30 기준), 일간 12/4 −0.16%"},
        {"name": "중국 100종 주간 등락(상승 87·하락 74·평균 +0.12%)",
         "url": "https://top.100ppi.com/sunsirs/detail-week---1.html",
         "note": "SunSirs 2026년 48주(11/30~12/4) · PP(라사) +7.73%, 사염화에틸렌 +10.36%"},
        {"name": "PP 현물 10,216.67위안·최근 1주 +6.79%",
         "url": "https://goodsfu.10jqka.com.cn/20261204/c682549943.shtml",
         "note": "同花顺/SunSirs, 2026-12-04 · 11/27 9,566.67 기준"},
        {"name": "중국 PP 가동률 63.70%·상업재고 63.63만 톤(−7.53%)",
         "url": "https://www.oilchem.net/26-1204-13-93b8de48fc1c3966.html",
         "note": "隆众资讯, 2026-12-04 · 주간 생산 67.44만 톤(−0.87%), 다운스트림 평균 42.91%"},
        {"name": "프로판 CP 730달러·PDH PP 마진 −1,946.74위안",
         "url": "https://www.oilchem.net/26-1204-08-c3ffa6e453fcbf01.html",
         "note": "隆众资讯, 2026-12-04 · 아람코 12월 CP, PP 가동률 63.70%, PP 주력 9,428위안(12/3)"},
        {"name": "BPA 9,220위안(+1.10% 일간, 주간 −6.77%)",
         "url": "https://goodsfu.10jqka.com.cn/20261204/c682566477.shtml",
         "note": "同花顺/SunSirs, 2026-12-04 · 11/30 9,640 → 12/4 9,220위안, 한 달 −17.75%"},
        {"name": "PC 13,683.33위안·가공 마진 1,170위안",
         "url": "https://www.oilchem.net/26-1204-17-3220329e1e7fb009.html",
         "note": "隆众资讯, 2026-12-04 · BPA 9,200위안, 여수·화동 상담가 12,100~13,850위안"},
        {"name": "PC 주간 −0.48%·한 달 −8.57%",
         "url": "https://marketpulsescope.com/prices/commodities/polycarbonate-pc-china/",
         "note": "Market Pulse Scope, 2026-12-04 · 11/1 14,966.67 → 12/4 13,683.33"},
        {"name": "구리·LME — 12,170달러, 양산 프리미엄 405달러, SHFE 재고 30,003톤(−15.4%)",
         "url": "https://www.admis.com/copper-weakness-persists/",
         "note": "ADM Investor Services, 2026-12-04 · LME 재고 347,525톤, 미국 81%, 현물-3개월 −57달러"},
        {"name": "SMM 양산 구리 주간 — 워런트 평균 388달러",
         "url": "https://news.metal.com/newscontent/FZSXK5CZMCMLNJTQRVAJ4GLEANZUET64MA34HLA-trading-in-the-market-heated-up-again-during-the-week-and-imported-copper-premiums-rose-smm-yangshan-copper-weekly-review",
         "note": "SMM, 2026-12-03 · 워런트 338~438달러, 보세구역 10,400톤(−2,300톤)"},
        {"name": "LME 주간 마감 — 아연 현물 프리미엄 112→−3달러",
         "url": "https://metalsmarket.org/article/market-review/yousejinshu-zhouping-20261205",
         "note": "2026-12-05 · LME 3M 구리 12,175(−1.26%), 알루미늄 2,842(+0.23%), 아연 3,541.50(−0.66%)"},
        {"name": "금 3,794.59달러(+3.90%)·은 46.31달러(+6%) 주간",
         "url": "https://ishookfinance.com/gold-second-straight-weekly-gain-comex-highest-settlement-since-nov-17-silver-biggest-weekly-rise-since-august-december-5-2026",
         "note": "Dow Jones/Reuters, 2026-12-04 · COMEX 12월물 금 3,756.40(+3.21%), 은 45.683(+5.83%)"},
        {"name": "금·은 마감(Kitco PM)",
         "url": "https://www.kitco.com/news/article/2026-12-04/gold-climbs-toward-3800-silver-gains-weak-us-jobs-data-lifts-metals-kitco",
         "note": "Kitco, 2026-12-04 · 금 3,793.40(+1.63%), 은 46.240(+0.95%), 12/9 FOMC 25bp 우세"},
        {"name": "비트코인 주간 4만3,215달러(−27.96%)·9주 연속 하락",
         "url": "https://news.aureaswap.com/2026-12-06-markets-bitcoin-ninth-weekly-loss-record",
         "note": "OKX 주봉, 2026-12-06 00:00 UTC · 주중 저점 40,787.10달러, 11/27 5만9,872달러"},
        {"name": "원·달러 1,322.70원 마감·장중 1,314.60원",
         "url": "https://www.chosun.com/economy/economy_general/2026/12/04/HAYGEYZZGVSTGMJVMMZDQZJQMY/",
         "note": "조선비즈, 2026-12-04 · 서울 종가 1,322.70원, 수출입은행 고시 1,321.00원, 코스피 −5.01%"},
        {"name": "한국환경공단 재활용가능자원 가격조사(2026년 11월분)",
         "url": "https://www.recycling-info.or.kr/rrs/stat/envStatList.do?s_nttSj=KEC007",
         "note": "2026-11-10 조사·11-25 게시 · PE 펠렛 983.9원, PP 펠렛 783.9원, PET 무색 1,120.6원, 다음 공표 12/26"},
        {"name": "국내 NCC 평균 가동률 62.4%(9월 말)",
         "url": "https://www.newsworks.co.kr/news/articleView.html?idxno=902157",
         "note": "산업통상자원부·한국석유화학협회 집계 인용, 2026-11-07"},
    ],
    "factCheck": {
        "title": "팩트체크 & 출처",
        "note": "값은 공개 고시·평가가와 거래소 통계로 확인했고 추정치를 넣지 않았습니다. 브렌트 주간 등락은 기준이 둘입니다. 표와 본문의 +0.9%는 2월물을 11/27 90.84달러와 12/4 91.63달러로 비교한 같은 계약 기준이고, −4%는 1월물 95.44달러에서 2월물로 이어 붙인 연속 근월물 기준입니다. 중국 PP 6.8%는 11/27 9,566.67위안 대비이고, SunSirs 주간표의 11/30 기준으로는 7.73%입니다. PP 가동률·재고·생산은 隆众资讯의 12/4 주간 집계(중국 기준)이며, 프로판 CP 730달러와 PDH 마진 −1,946.74위안은 같은 기관의 12/3~4 자료입니다. PC 13,683.33위안은 SunSirs 현물(위안/톤, 부가세 포함)이고 가공 마진 1,170위안은 12/4 하루 값입니다. 구리 −1.67%는 LME 현물 결제가 기준이며 3개월물은 −1.26%로 다릅니다. 양산 프리미엄 405달러는 12/3 SMM·ADM 보도값이고 주간 워런트 평균은 388달러입니다. 아연 현물 −3.8%는 Budel 제련소 중단으로 벌어졌던 현물 프리미엄이 풀린 결과로, 3개월물 낙폭(−0.7%)과 다릅니다. 나프타는 CFR Japan 12/4 평가가 811.75달러를 썼고, 12/3 MOPJ는 839.75달러였습니다. 원·달러 1,321.00원은 수출입은행 12/4 고시이고 서울 외환시장 종가는 1,322.70원입니다. 비트코인은 OKX 주봉 마감 4만3,215달러(12/6 00:00 UTC)로, 거래소별 종가가 다릅니다. 재생원료는 2026년 11월 공시값이고 다음 공표는 12월 26일입니다.",
        "sources": [
            {"name": "브렌트 2월물 91.63달러·1월물 95.44달러", "note": "Dow Jones Market Data·Reuters, 2026-12-04"},
            {"name": "중국 PP 10,216.67위안·가동률 63.70%", "note": "SunSirs·隆众资讯, 2026-12-04"},
            {"name": "PC 13,683.33위안·BPA 9,220위안", "note": "SunSirs, 2026-12-04"},
            {"name": "LME 구리 현물 12,106.50달러·양산 405달러", "note": "Westmetall·SMM·ADM, 2026-12-04"},
            {"name": "금 3,794.92달러·은 46.313달러", "note": "Kitco·GoldPrice, 2026-12-04 마감"},
            {"name": "재생원료 PE 펠렛 983.9원·PP 펠렛 783.9원", "note": "한국환경공단 2026년 11월 공시"},
        ],
    },
    "disclaimer": "이 글은 공개 고시·평가가와 거래소 통계, 공개 보도만으로 작성했습니다. 브렌트 등락률은 계약 만기(롤오버)에 따라 같은 주에도 기준별로 달라지므로 계약을 확인해야 합니다. 중국 현물가는 위안/톤 국내 거래가로 한국 수입 견적가와 다르고, LME 현물과 3개월물은 방향이 다를 수 있습니다. 재생원료는 월간 공시값이라 주간 신재 시세와 기준일이 다릅니다. 수입 계약의 실제 단가·관세·환율 적용은 품목 분류와 계약 조건에 따라 달라집니다.",
    "pdf": {
        "interpretation": [
            "<b>공급이 올린 PP, 수요는 42.9%에 머물렀다.</b> 중국 PP 현물은 6.8% 올랐지만 가동률 63.70%, 주간 생산 67.44만 톤(−15.8%), 상업 재고 63.63만 톤(−7.53%)으로 감산이 만든 상승입니다. 다운스트림 평균 가동률은 42.9%, 수출 마진은 −72.5달러입니다.",
            "<b>브렌트 +0.9%와 −4%는 같은 주의 다른 계약입니다.</b> 1월물 95.44달러가 만기되며 2월물 90.84→91.63달러(+0.87%)가 근월물이 됐고, 연속 근월물로 이으면 4.0% 하락입니다. EIA 재고 +330만 배럴, 고용 −6,000명, 파키스탄 중재, IEA 4분기 과잉 170만 b/d가 겹쳤습니다.",
            "<b>중국은 조이고 미국은 넘친다.</b> 양산 프리미엄 405달러(3개월 전 73달러), SHFE 재고 30,003톤(−15.4%)인데 LME 재고 34만7,525톤 중 81%가 미국 창고에 있습니다. 현물은 3개월물보다 57달러 싸고, 아연 현물 −3.8%는 Budel 중단 프리미엄이 풀린 결과입니다.",
            "<b>금·은은 안전자산, 원화는 강세.</b> 금 3,794.92달러(+3.9%)·은 46.313달러(+6.2%)는 NSA 양자 경고발 비트코인 급락과 고용 쇼크가 키웠습니다. 비트코인은 9주 연속 하락해 4만3,215달러, 원·달러는 1,321.00원으로 1.6% 내렸습니다.",
            "<b>재생원료는 방향이 갈린다.</b> 신재 PP 상승으로 재생 PP 펠렛 783.9원/kg의 경쟁력은 살았고, 신재 PC가 11월에 8.6% 싸져 재생 PC는 할인 폭을 더 벌려야 합니다. 다음 공시는 12/26입니다.",
        ],
        "chain": [
            ("원유", "브렌트 2월물 91.63달러(+0.9%) · 두바이 84.61달러(−4.9%) · EIA 원유 재고 +330만 배럴"),
            ("나프타", "CFR Japan 811.75달러(−1.9%, 주중 839.75) · 한국 12월 물량 확보 완료, 1월 80% 이상"),
            ("기초유분", "벤젠 7,843.33위안(+5.85%) · PP 10,216.67위안(+6.8%) · PDH PP 마진 −1,946위안"),
            ("중간재", "PC 13,683.33위안(−0.5%) · BPA 9,220위안(−4.4%) · PC 가공 마진 1,170위안"),
            ("수출·운임", "SCFI 3,606.44(+36.9p) · BDI 3,298(+5.1%) · 원·달러 1,321.00원(−1.6%)"),
        ],
        "checkpoints": [
            "12/9 미국 FOMC — 25bp 인상 92.6% 반영. 12/10 11월 CPI까지 확인해 금·은과 달러 방향을 판단.",
            "중국 PP — 가동률 63%대 유지와 정기보수 설비 복귀, 연말 재고 축적 여부가 이번 반등의 수명을 결정.",
            "12/26 한국환경공단 재생원자재 공시 — 12월 조사분에 신재 PP 급등과 신재 PC 하락이 얼마나 반영되는지.",
            "1분기 공급 — S-Oil 샤힌 180만 톤, 페트로차이나 타림 120만 톤 등 신규 물량과 호르무즈 중재 진전.",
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

# market.json — 나프타 기준 정정 + 크립토 하이라이트 갱신
mkt = json.load(open(os.path.join(ROOT, "data/market.json"), encoding="utf-8"))
w = mkt["periods"]["weekly"]
for g in w["groups"]:
    for r in g["rows"]:
        if r.get("code") == "NAP-JP":
            r["prev"] = 827.25
            r["price"] = 811.75
            r["change"] = -15.5
            r["changePct"] = -1.87
            r["date"] = "2026-12-04"
            r["note"] = "CFR Japan 11/27 827.25달러 → 12/4 811.75달러(−1.9%). 주중 12/3 839.75달러까지 올랐다가 금요일 −28달러."
            r["sourceName"] = "CommodityScope CFR Japan 평가가"
            r["sourceUrl"] = "https://commodityscope.com/markets/naphtha-japan-cfr"
for h in w["highlights"]:
    if "비트코인" in h["title"]:
        h["title"] = "비트코인 4만3,215달러 — 주간 28%, 9주 연속 하락"
        h["text"] = "비트코인은 11/27 5만9,872달러에서 12/4 4만8,060달러(24시간 −9.1%)로 밀린 뒤 12/5 장중 4만787달러까지 빠졌고, OKX 주봉은 4만3,215달러(−27.96%)로 9주 연속 하락했습니다. 2022년 FTX 주간(−22%)보다 큰 낙폭입니다. 미국 현물 ETF에서는 12/3 하루 7억1,560만 달러가 순유출됐고, NSA의 양자컴퓨팅 경고가 매도를 키웠습니다. 금은 3,794.92달러(+1.8%)로 주간 3.9% 올라 대체 수요를 확인했습니다."
json.dump(mkt, open(os.path.join(ROOT, "data/market.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("market.json ok")

# ticker
site = json.load(open(os.path.join(ROOT, "data/site.json"), encoding="utf-8"))
ticker = [t for t in site.get("ticker", []) if t.get("articleId") != AID]
ticker.insert(0, {"text": "주간 원자재 — PP 6.8% 상승은 감산·프로판값, 브렌트는 만기 롤오버로 +0.9%와 −4%", "articleId": AID})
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
