#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""market.html(한국어)에 「2027년 환율·원자재 전망 컨센서스」 섹션을 넣습니다.

- 생성 마커(PRACTICAL / PC-FLOW / UC-TABLE 등) 밖에 넣어 매일 자동 갱신이 덮어쓰지 않습니다.
- 여러 번 실행해도 안전합니다(같은 id 섹션이 있으면 교체).
- 외국어판(en/zh/ja)은 tools/build.py 의 i18n 파이프라인이 이 한국어 원문에서 만듭니다.
"""
import re, os

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(ROOT, "market.html")
AID = "outlook-2027-fx-commodities-consensus-20261202"

SECTION = f'''<!-- OUTLOOK-2027:START -->
<div class="container">
<section class="pr-section o27" id="outlook-2027" aria-labelledby="o27-title">
  <div class="gl-head">
    <div class="gl-head-main">
      <span class="kicker">2027 OUTLOOK CONSENSUS</span>
      <h2 id="o27-title">2027년 환율·원자재 전망 — 국내외 21개 기관을 한 표에</h2>
      <p class="gl-sub">2026년 10~11월에 공개된 2027년 전망만 모았습니다. 발표일과 전망 기준(연평균·연말·분기)을 그대로 적었고, 확인되지 않은 값은 넣지 않았습니다. 2027년 전망을 아직 내지 않은 기관은 '미발간'으로 표시했습니다. 기준일 2026년 12월 2일.</p>
    </div>
    <div class="gl-head-side"><a class="mk-back" href="/a/{AID}.html">기획 기사 전문 →</a></div>
  </div>

  <div class="o27-sum">
    <div class="o27-card">
      <span class="o27-k">원/달러 · 2027년 연평균</span>
      <b class="o27-v">1,280~1,400원</b>
      <span class="o27-n">연평균을 밝힌 8곳의 범위 · 중간값 1,323원 · 가장 많은 구간 1,300~1,330원</span>
    </div>
    <div class="o27-card">
      <span class="o27-k">브렌트 · 2027년 연평균</span>
      <b class="o27-v">79~88달러</b>
      <span class="o27-n">4곳의 범위 · 중간값 83달러 · EIA는 1분기 94.90달러, 4분기 76.94달러</span>
    </div>
    <div class="o27-card">
      <span class="o27-k">구리 · 2027년</span>
      <b class="o27-v">1만1,000~1만5,400달러</b>
      <span class="o27-n">세계은행 1만3,000달러 중심 · JP모건 1만1,000달러 · 골드만삭스 1만5,400달러</span>
    </div>
    <div class="o27-card">
      <span class="o27-k">금 · 2027년 연말</span>
      <b class="o27-v">4,250~5,250달러</b>
      <span class="o27-n">세계은행 연평균 4,250달러 · JP모건 4분기 4,500달러 · 모건스탠리 4분기 5,250달러</span>
    </div>
  </div>

  <h3 class="o27-h3">환율 — 2027년 원/달러</h3>
  <div class="pr-scroll">
    <table class="pr-table o27-tbl">
      <thead><tr><th>기관</th><th>발표일</th><th>2027년 전망</th><th>경로·비고</th></tr></thead>
      <tbody>
        <tr><td>KIET 산업연구원</td><td>11.23</td><td>연평균 1,325원</td><td>상반기 1,330 · 하반기 1,320원, 점진적 하향</td></tr>
        <tr><td>KB국민은행</td><td>11.26</td><td>연평균 1,320원</td><td>1,270~1,380원, 상고하저</td></tr>
        <tr><td>신한투자증권</td><td>10.26</td><td>연평균 1,330원</td><td>1분기 1,300 → 4분기 1,370원, 연말 1,390원</td></tr>
        <tr><td>한화투자증권</td><td>10.26</td><td>연평균 1,300원</td><td>1분기 1,350 → 4분기 1,270원</td></tr>
        <tr><td>교보증권</td><td>10.27</td><td>연평균 1,310원</td><td>2분기 1,280원 저점 → 4분기 1,340원</td></tr>
        <tr><td>iM증권</td><td>11월</td><td>연평균 1,280원</td><td>2분기 1,265원 저점 → 연말 1,290원</td></tr>
        <tr><td>흥국증권</td><td>11.11</td><td>연평균 1,327원</td><td>1,300~1,360원, 연말 1,300원</td></tr>
        <tr><td>상상인증권</td><td>11.02</td><td>연평균 1,400원</td><td>1분기 1,370 → 4분기 1,440원</td></tr>
        <tr><td>골드만삭스</td><td>11.24</td><td>2027년 말 1,280원</td><td>달러 약세 시 1,250원 이하 가능</td></tr>
        <tr><td>키움증권</td><td>10월</td><td>연평균 미제시</td><td>연초 1,300원 하회 후 하반기 반등</td></tr>
        <tr><td>한국은행</td><td>11.26</td><td>환율 전망 미제시</td><td>2027년 성장 4.1% · 소비자물가 2.4%</td></tr>
        <tr><td>KDI</td><td>11.18</td><td>환율 전망 미제시</td><td>두바이유 86달러 전제 · 성장 3.9%</td></tr>
        <tr><td>현대경제연구원</td><td>09.11</td><td>환율 전망 미제시</td><td>성장 2.4% · 환율 상승의 물가 파급 경고</td></tr>
        <tr><td>삼성글로벌리서치</td><td>—</td><td>2027년 전망 미발간</td><td>공개된 2027년 경제전망을 확인하지 못함</td></tr>
        <tr><td>LG경영연구원</td><td>—</td><td>2027년 전망 미발간</td><td>예년 12월 하순 발표, 최신판은 2025.12.22 2026년 전망</td></tr>
      </tbody>
    </table>
  </div>

  <h3 class="o27-h3">유가·비철 — 2027년 브렌트·구리·금</h3>
  <div class="pr-scroll">
    <table class="pr-table o27-tbl">
      <thead><tr><th>기관</th><th>발표일</th><th>브렌트</th><th>구리</th><th>금</th><th>비고</th></tr></thead>
      <tbody>
        <tr><td>미국 EIA</td><td>11.10</td><td>연평균 85.78달러</td><td>—</td><td>—</td><td>1분기 94.90 → 4분기 76.94달러, WTI 80.54달러</td></tr>
        <tr><td>골드만삭스</td><td>11.15</td><td>연평균 88달러</td><td>1만5,400달러</td><td>연말 4,650달러</td><td>연말 브렌트 78달러, 구리 조정 시 1만4,500~4,600달러</td></tr>
        <tr><td>모건스탠리</td><td>11월</td><td>4분기 75달러</td><td>—</td><td>4분기 5,250달러</td><td>2분기 5,000달러 → 4분기 5,250달러</td></tr>
        <tr><td>JP모건</td><td>11.23</td><td>상반기 70달러대 후반 → 하반기 60달러대 후반</td><td>1만1,000달러</td><td>4분기 4,500달러</td><td>아연 3,400달러 · 알루미늄 연말 2,500달러</td></tr>
        <tr><td>뱅크오브아메리카</td><td>11.23</td><td>연평균 80달러</td><td>—</td><td>5,000달러 상회</td><td>WTI 74달러 · 금은 연준 인상 종료 후</td></tr>
        <tr><td>세계은행</td><td>10.28</td><td>연평균 79달러</td><td>1만3,000달러</td><td>평균 4,250달러</td><td>알루미늄 3,100달러 · 은 62달러 · 2028년 브렌트 70달러</td></tr>
        <tr><td>KDI</td><td>11.18</td><td>두바이 86달러</td><td>—</td><td>—</td><td>2026년 94달러보다 9% 낮은 전제</td></tr>
        <tr><td>KIET 산업연구원</td><td>11.23</td><td>두바이 86.6달러</td><td>—</td><td>—</td><td>2026년 94.1달러보다 7.9% 낮은 전제</td></tr>
      </tbody>
    </table>
  </div>

  <h3 class="o27-h3">수입·제조 실무자에게 남는 네 가지</h3>
  <ul class="o27-imp">
    <li><b>환율 1,300원 초반</b> — 달러 결제 수입 단가에는 우호적입니다. 다만 1분기 고점·하반기 반등(신한·교보)과 연말 1,280원(골드만삭스)까지 갈리므로, 2027년 연간 계약은 1,270~1,400원 밴드로 환차 손익을 먼저 계산해 두는 편이 안전합니다.</li>
    <li><b>유가 80달러대</b> — 나프타·PP·PE 원가에는 하락 압력입니다. 그러나 EIA는 1분기 브렌트를 94.90달러로 봅니다. 상반기 매입은 나눠서 하고, 하반기 단가 인하 협상 여지를 남겨 두십시오.</li>
    <li><b>구리 1만3,000달러 이상</b> — 전선·부스바·금속 부품·포장재 원가는 내려오기 어렵습니다. 재생 PC·ABS 계열은 원료(벤젠·페놀·BPA) 하락과 AI 설비 수요가 맞서는 구간입니다.</li>
    <li><b>미발간 3곳</b> — 삼성글로벌리서치·LG경영연구원·현대경제연구원의 2027년 전망은 확인되지 않았습니다(LG는 예년 12월 하순 발표). 나오면 이 표를 갱신하고, 그때까지는 확인된 21개 기관 수치만 인용합니다.</li>
  </ul>

  <p class="pr-note">출처: 한국은행 「경제전망보고서」 2026-11-26 · KDI 「경제전망」 2026-11-18 · KIET 「2027년 경제·산업 전망」 2026-11-23 · KB국민은행 자본시장사업그룹 2026-11-26 · 교보증권 2026-10-27 · 신한·한화·iM·흥국·상상인·키움 증권사 2027년 전망 · 골드만삭스 2026-11-15·11-24 · 모건스탠리 2027 글로벌 전망 · JP모건 2026-11-23 · 뱅크오브아메리카 2026-11-23 · 미국 EIA STEO 2026-11-10 · 세계은행 「Commodity Markets Outlook」 2026-10-28. 전망치는 각 기관이 밝힌 기준(연평균·연말·분기) 그대로이며, 기준이 다른 값을 평균 내지 않았습니다. <a href="/a/{AID}.html">기획 기사 전문 보기 →</a></p>
</section>
</div>
<!-- OUTLOOK-2027:END -->
'''

CSS = '''
/* 2027 outlook consensus (market.html) */
.o27 .o27-sum{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:14px 0 6px}
.o27-card{border:1px solid var(--rule);background:var(--paper-2);border-radius:10px;padding:11px 12px;min-width:0}
.o27-k{display:block;font-size:11px;color:var(--muted);font-weight:600;letter-spacing:.02em;overflow-wrap:anywhere}
.o27-v{display:block;font-size:19px;font-weight:800;margin:3px 0 2px;font-variant-numeric:tabular-nums;overflow-wrap:anywhere;line-height:1.2}
.o27-n{display:block;font-size:11.5px;color:var(--muted);line-height:1.5;overflow-wrap:anywhere}
.o27-h3{font-size:15px;font-weight:800;margin:22px 0 0;letter-spacing:-.01em}
.o27-tbl{min-width:560px}
.o27-tbl th:first-child,.o27-tbl td:first-child{min-width:104px;white-space:normal}
.o27-tbl td{vertical-align:top}
.o27-tbl td:last-child{white-space:normal;min-width:150px;text-align:left;color:var(--muted)}
.o27-imp{margin:8px 0 0;padding-left:19px;font-size:12.8px;line-height:1.68}
.o27-imp li{margin:6px 0;overflow-wrap:anywhere}
.o27-imp b{font-weight:800}
@media(max-width:560px){
  .o27-v{font-size:16px}
  .o27-tbl{font-size:10.5px;min-width:520px}
}
'''


def main():
    s = open(PAGE, encoding="utf-8").read()
    if "<!-- OUTLOOK-2027:START -->" in s:
        s = re.sub(r"<!-- OUTLOOK-2027:START -->.*?<!-- OUTLOOK-2027:END -->\n?", "", s, flags=re.S)
    anchor = "<!-- PRACTICAL-TOP:END -->\n"
    if anchor not in s:
        raise SystemExit("anchor not found")
    s = s.replace(anchor, anchor + SECTION, 1)
    # CSS 한 번만 추가
    css_path = os.path.join(ROOT, "assets", "css", "practical.css")
    css = open(css_path, encoding="utf-8").read()
    if "2027 outlook consensus (market.html)" not in css:
        css = css.rstrip() + "\n" + CSS
        open(css_path, "w", encoding="utf-8").write(css)
    # 캐시 버전 올리기
    s = s.replace("assets/css/practical.css?v=20261202c", "assets/css/practical.css?v=20261202d")
    open(PAGE, "w", encoding="utf-8").write(s)
    print("inserted, bytes:", len(s))


if __name__ == "__main__":
    main()
