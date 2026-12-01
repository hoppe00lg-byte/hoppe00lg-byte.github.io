#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""market.html 4개국어 상단에 「시황판 이용 가이드」 박스를 넣습니다.

- 위치: 상단 바로가기(pr-top) 아래, 첫 데이터 표(2027 전망 섹션·실시간 시세) 위
- 외국어판은 이 스크립트가 직접 그 언어 HTML을 넣습니다(한글 0자).
- 여러 번 실행해도 안전(같은 마커 블록은 교체).
"""
import os, re

ROOT = os.path.dirname(os.path.abspath(__file__))

T = {
"ko": {
 "kicker": "HOW TO USE THIS BOARD",
 "title": "시황판 이용 가이드 — 무엇을 어떻게 보나요?",
 "see_h": "이 페이지에서 볼 수 있는 것",
 "see": [
   ("유가·환율 실시간", "WTI·브렌트·두바이와 원/달러·엔·위안을 60초마다 갱신"),
   ("관세청 HS 단가", "PC·PP·PE·ABS·PET 수입·수출 실거래 단가(USD/kg)"),
   ("중국 플라스틱 현물", "SunSirs PC·ABS·PA6·PA66·POM·PBT 일간·주간·월간"),
   ("매입·관망 시그널", "유가가 원료값에 2~4주 늦게 반영되는 시차 계산"),
   ("2027년 기관 전망", "국내외 21개 기관 환율·유가·구리·금 컨센서스"),
 ],
 "steps_h": "실무자가 보는 3단계",
 "steps": [
   ("① 원가 방향", "유가·나프타·중국 현물로 원료값이 오르는지 내리는지 먼저 봅니다."),
   ("② 내 원가 대조", "원/달러 환율과 관세청 HS 단가로 우리 회사 수입 단가와 맞춰 봅니다."),
   ("③ 발주 타이밍", "매입·관망 시그널과 2027년 기관 전망을 함께 보고 이번 달 물량을 정합니다."),
 ],
 "chips": [("실시간 시세", "#market-quotes"), ("HS 단가", "#practical-hs"), ("중국 현물", "#practical-sunsirs"),
           ("매입 시그널", "#practical-signal"), ("2027 전망", "#outlook-2027"), ("산업 계통도", "#industry-flow")],
},
"en": {
 "kicker": "HOW TO USE THIS BOARD",
 "title": "How to use this market board — what to read, and in what order",
 "see_h": "What this page shows",
 "see": [
   ("Live oil and FX", "WTI, Brent, Dubai and USD/KRW, JPY, CNH refreshed every 60 seconds"),
   ("Customs unit prices", "Actual import and export unit prices for PC, PP, PE, ABS and PET (USD/kg)"),
   ("China plastic spot", "SunSirs PC, ABS, PA6, PA66, POM and PBT, daily, weekly and monthly"),
   ("Buy-or-wait signal", "The 2–4 week lag before crude oil reaches raw-material prices"),
   ("2027 institution outlooks", "FX, oil, copper and gold forecasts from 21 institutions"),
 ],
 "steps_h": "Three steps for practitioners",
 "steps": [
   ("① Cost direction", "Start with oil, naphtha and Chinese spot to see whether feedstock is rising or falling."),
   ("② Check your own cost", "Match USD/KRW and Customs HS unit prices against what your company actually pays."),
   ("③ Time the order", "Use the buy-or-wait signal with the 2027 outlooks to size this month's purchase."),
 ],
 "chips": [("Live quotes", "#market-quotes"), ("HS unit price", "#practical-hs"), ("China spot", "#practical-sunsirs"),
           ("Buy signal", "#practical-signal"), ("2027 outlook", "#outlook-2027"), ("Industry flow", "#industry-flow")],
},
"zh": {
 "kicker": "HOW TO USE THIS BOARD",
 "title": "行情板使用指南 — 看什么，按什么顺序看",
 "see_h": "这一页能看到什么",
 "see": [
   ("油价·汇率实时", "WTI、布伦特、迪拜与美元/韩元、日元、人民币每60秒更新"),
   ("海关HS单价", "PC、PP、PE、ABS、PET 实际进出口单价（美元/kg）"),
   ("中国塑料现货", "SunSirs PC、ABS、PA6、PA66、POM、PBT 日·周·月变动"),
   ("买入·观望信号", "油价传导到原料价通常滞后2~4周的计算"),
   ("2027年机构展望", "国内外21家机构的汇率、油价、铜、黄金预测"),
 ],
 "steps_h": "实务者的三个步骤",
 "steps": [
   ("① 成本方向", "先用油价、石脑油和中国现货判断原料在涨还是在跌。"),
   ("② 对照自身成本", "用美元/韩元汇率与海关HS单价对照本公司的实际进口单价。"),
   ("③ 决定下单时点", "结合买入·观望信号与2027年展望，确定本月采购量。"),
 ],
 "chips": [("实时行情", "#market-quotes"), ("HS单价", "#practical-hs"), ("中国现货", "#practical-sunsirs"),
           ("买入信号", "#practical-signal"), ("2027展望", "#outlook-2027"), ("产业流程图", "#industry-flow")],
},
"ja": {
 "kicker": "HOW TO USE THIS BOARD",
 "title": "市況ボードの使い方 — 何を、どの順で見るか",
 "see_h": "このページで見られるもの",
 "see": [
   ("原油・為替のリアルタイム", "WTI・ブレント・ドバイとドル/ウォン・円・元を60秒ごとに更新"),
   ("税関HS単価", "PC・PP・PE・ABS・PETの実際の輸出入単価（USD/kg）"),
   ("中国プラスチック現物", "SunSirsのPC・ABS・PA6・PA66・POM・PBTの日次・週次・月次"),
   ("買い・様子見シグナル", "原油が原料価格に2～4週間遅れて反映される時間差の計算"),
   ("2027年機関見通し", "国内外21機関の為替・原油・銅・金の予測"),
 ],
 "steps_h": "実務者の3ステップ",
 "steps": [
   ("① コストの方向", "まず原油・ナフサ・中国現物で原料が上がるか下がるかを見ます。"),
   ("② 自社コストと照合", "ドル/ウォンと税関HS単価で、自社の実際の輸入単価と突き合わせます。"),
   ("③ 発注のタイミング", "買い・様子見シグナルと2027年見通しを合わせて今月の数量を決めます。"),
 ],
 "chips": [("リアルタイム相場", "#market-quotes"), ("HS単価", "#practical-hs"), ("中国現物", "#practical-sunsirs"),
           ("買いシグナル", "#practical-signal"), ("2027年見通し", "#outlook-2027"), ("産業フロー", "#industry-flow")],
},
}

PAGES = [("market.html", "ko"), ("en/market.html", "en"), ("zh/market.html", "zh"), ("ja/market.html", "ja")]
MARK_START = "<!-- MARKET-GUIDE:START -->"
MARK_END = "<!-- MARKET-GUIDE:END -->"


def build(lang):
    d = T[lang]
    see = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in d["see"])
    steps = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in d["steps"])
    chips = "".join(f'<a href="{h}">{t}</a>' for t, h in d["chips"])
    return f'''{MARK_START}
<div class="container">
<section class="mg-box" aria-labelledby="mg-title">
  <div class="mg-head">
    <span class="kicker">{d["kicker"]}</span>
    <h2 id="mg-title">{d["title"]}</h2>
  </div>
  <div class="mg-cols">
    <div class="mg-col">
      <h3>{d["see_h"]}</h3>
      <ul class="mg-list">{see}</ul>
    </div>
    <div class="mg-col">
      <h3>{d["steps_h"]}</h3>
      <ol class="mg-steps">{steps}</ol>
    </div>
  </div>
  <div class="mg-chips" aria-label="Jump to section">{chips}</div>
</section>
</div>
{MARK_END}
'''


CSS = '''
/* 시황판 이용 가이드 (market.html 상단) */
.mg-box{border:1px solid var(--rule);background:var(--paper-2);border-radius:12px;padding:13px 15px;margin:10px 0 4px}
.mg-head .kicker{display:block;font-size:10px;letter-spacing:.14em;color:var(--accent);font-weight:700}
.mg-head h2{font-family:var(--serif);font-size:clamp(17px,2.2vw,21px);font-weight:900;letter-spacing:-.02em;line-height:1.3;margin:4px 0 0}
.mg-cols{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px;margin-top:10px}
.mg-col h3{font-size:12px;font-weight:800;margin:0 0 5px;color:var(--ink)}
.mg-list,.mg-steps{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.mg-list li,.mg-steps li{font-size:11.8px;line-height:1.5;overflow-wrap:anywhere;padding-left:10px;position:relative;color:var(--ink-3)}
.mg-list li::before{content:"·";position:absolute;left:2px;color:var(--accent);font-weight:800}
.mg-list li b,.mg-steps li b{color:var(--ink);font-weight:700}
.mg-list li span,.mg-steps li span{margin-left:4px}
.mg-chips{display:flex;gap:6px;overflow-x:auto;margin-top:11px;padding-bottom:2px;scrollbar-width:none;-ms-overflow-style:none}
.mg-chips::-webkit-scrollbar{display:none}
.mg-chips a{flex:0 0 auto;padding:6px 10px;border:1px solid var(--rule);border-radius:999px;background:#fff;text-decoration:none;color:var(--ink);font-size:11.5px;font-weight:600;white-space:nowrap}
.mg-chips a:hover{border-color:var(--accent);color:var(--accent)}
@media(max-width:720px){.mg-cols{grid-template-columns:1fr;gap:10px}.mg-list li,.mg-steps li{font-size:11.3px}}
'''


def main():
    css_path = os.path.join(ROOT, "assets", "css", "practical.css")
    css = open(css_path, encoding="utf-8").read()
    if "시황판 이용 가이드" not in css:
        css = css.rstrip() + "\n" + CSS
        open(css_path, "w", encoding="utf-8").write(css)

    for fname, lang in PAGES:
        p = os.path.join(ROOT, fname)
        s = open(p, encoding="utf-8").read()
        s = re.sub(re.escape(MARK_START) + r".*?" + re.escape(MARK_END) + r"\n?", "", s, flags=re.S)
        anchor = "<!-- PRACTICAL-TOP:END -->\n"
        if anchor not in s:
            raise SystemExit(f"anchor not found in {fname}")
        s = s.replace(anchor, anchor + build(lang), 1)
        s = s.replace("practical.css?v=20261202f", "practical.css?v=20261202g")
        open(p, "w", encoding="utf-8").write(s)
        print("inserted", fname)


if __name__ == "__main__":
    main()
