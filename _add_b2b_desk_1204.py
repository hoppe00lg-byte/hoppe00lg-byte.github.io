#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""INSIGHT BRIEF — B2B 1단계: 4개국어 메인 B2B 3종 카드 + 계산기 견적 CTA 삽입.

- index.html / en/ zh/ ja/index.html : 히어로 아래 'B2B DESK' 3카드 섹션
- sourcing.html · mfg-cost.html · margin-kr.html (4개국어) : 결과 영역 하단 견적 CTA
- 4개국어 공통으로 assets/css/b2b.css 링크 추가
멱등: IB:B2B-DESK / IB:B2B-QUOTE 마커가 있으면 건너뛴다.
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
CSS_VER = "20261204a"

CARDS = {
    "ko": {
        "title": "소싱 · 물류 · 원가를 숫자로 끝까지 확인하는 무역 도구",
        "lead": "품목과 조건만 넣으면 창고에 닿는 원가까지 계산합니다. 모두 무료이고, 입력한 값은 브라우저 밖으로 나가지 않습니다.",
        "go": "계산기 열기",
        "items": [
            ("sourcing.html", "GLOBAL SOURCING", "글로벌 소싱 도착원가",
             "공급사 FOB 단가에 국제운임·보험료·관세·부가세·통관·내륙운송을 더해 개당 착지원가를 계산합니다.",
             ["B2B·B2C·C2C", "관세·부가세 자동", "손익분기 판가"]),
            ("freight.html", "FREIGHT DESK", "해상운임·수입물류비 비교",
             "선사별 해상운임과 THC·서류비·내륙운송을 같은 조건에 넣어 총물류비를 나란히 비교합니다.",
             ["수입·수출", "20·40ft·LCL", "총물류비"]),
            ("mfg-cost.html", "LANDED COST", "제조·외주 원가",
             "재료비·임가공·수율·금형 상각과 개당 물류비를 넣어 개당 원가와 손익분기 수량을 뽑습니다.",
             ["직접생산 vs 외주", "금형 상각", "BEP 수량"]),
        ],
        "q_kicker": "NEXT STEP · REQUEST A QUOTE",
        "q_title": "계산 결과를 실제 견적으로 확인하세요",
        "q_desc": "숫자는 여기까지입니다. 품목·물량·항로를 알려 주시면 실제 운임과 조달 조건을 확인하는 다음 단계로 이어집니다. 견적 요청에는 비용이 들지 않습니다.",
        "q_btn1": "실제 견적·소싱 의뢰하기",
        "q_btn2": "문의 남기기",
    },
    "en": {
        "title": "Trade tools that take sourcing, freight and cost all the way to a number",
        "lead": "Enter an item and its terms, and the calculation runs to what it costs at your warehouse. All free, and nothing you type leaves your browser.",
        "go": "Open calculator",
        "items": [
            ("sourcing.html", "GLOBAL SOURCING", "Global sourcing landed cost",
             "Adds international freight, insurance, duty, VAT, clearance and inland haulage to a supplier's FOB price to get the landed cost per unit.",
             ["B2B · B2C · C2C", "Duty & VAT", "Break-even price"]),
            ("freight.html", "FREIGHT DESK", "Ocean freight & import logistics",
             "Puts ocean freight, THC, documentation and inland haulage on the same terms so total logistics cost can be compared by carrier.",
             ["Import · export", "20/40ft · LCL", "Total cost"]),
            ("mfg-cost.html", "LANDED COST", "Manufacturing & outsourced cost",
             "Combines material, tolling, yield, mould amortisation and per-unit logistics into unit cost and break-even quantity.",
             ["In-house vs outsourced", "Mould amortisation", "BEP quantity"]),
        ],
        "q_kicker": "NEXT STEP · REQUEST A QUOTE",
        "q_title": "Turn the calculation into a real quote",
        "q_desc": "The numbers end here. Send the item, volume and route, and we take it to the next step of checking actual freight and supply terms. Sending a request costs nothing.",
        "q_btn1": "Request a freight & sourcing quote",
        "q_btn2": "Send an inquiry",
    },
    "zh": {
        "title": "把采购、物流、成本一路算成数字的贸易工具",
        "lead": "填入品名与条件，一直算到货物进仓的成本。全部免费，输入内容不会离开浏览器。",
        "go": "打开计算器",
        "items": [
            ("sourcing.html", "GLOBAL SOURCING", "全球采购到岸成本",
             "在供应商 FOB 价格上加入国际运费、保险、关税、增值税、清关与内陆运输，算出每单位到岸成本。",
             ["B2B · B2C · C2C", "关税·增值税", "盈亏平衡价"]),
            ("freight.html", "FREIGHT DESK", "海运运价与进口物流",
             "把海运费、THC、单证费与内陆运输放在同一条件下，按船公司比较总物流成本。",
             ["进口·出口", "20/40英尺·拼箱", "总物流成本"]),
            ("mfg-cost.html", "LANDED COST", "制造与外包成本",
             "把材料费、加工费、良率、模具摊销与单件物流合在一起，算出单位成本与盈亏平衡数量。",
             ["自产 vs 外包", "模具摊销", "盈亏平衡量"]),
        ],
        "q_kicker": "下一步 · 索取报价",
        "q_title": "把计算结果变成真实报价",
        "q_desc": "数字到这里为止。告诉我们品名、数量与航线，我们会进入核实实际运费与供货条件的下一步。提交询价不产生费用。",
        "q_btn1": "索取运费·采购报价",
        "q_btn2": "留言咨询",
    },
    "ja": {
        "title": "調達・物流・コストを最後まで数字で確かめる貿易ツール",
        "lead": "品目と条件を入れると、倉庫に届くまでのコストまで計算します。すべて無料で、入力内容がブラウザの外に出ることはありません。",
        "go": "計算機を開く",
        "items": [
            ("sourcing.html", "GLOBAL SOURCING", "グローバル調達の着地原価",
             "サプライヤーのFOB価格に国際運賃・保険・関税・付加価値税・通関・内陸輸送を加え、1個あたりの着地原価を計算します。",
             ["B2B・B2C・C2C", "関税・VAT", "損益分岐価格"]),
            ("freight.html", "FREIGHT DESK", "海上運賃・輸入物流",
             "海上運賃・THC・書類費・内陸輸送を同じ条件で並べ、船社ごとの総物流コストを比べます。",
             ["輸入・輸出", "20/40ft・LCL", "総物流コスト"]),
            ("mfg-cost.html", "LANDED COST", "製造・外注コスト",
             "材料費・加工費・歩留まり・金型償却・個口物流を合わせ、1個あたり原価と損益分岐数量を出します。",
             ["内製 vs 外注", "金型償却", "BEP数量"]),
        ],
        "q_kicker": "次のステップ · 見積依頼",
        "q_title": "計算結果を実際の見積につなげる",
        "q_desc": "数字はここまでです。品目・数量・航路をお知らせいただければ、実際の運賃と調達条件を確認する次の手続きに進みます。見積依頼自体に費用はかかりません。",
        "q_btn1": "運賃・調達の見積を依頼",
        "q_btn2": "問い合わせる",
    },
}


def desk_block(lang):
    c = CARDS[lang]
    cards = []
    for href, kicker, title, desc, tags in c["items"]:
        tag_html = "".join("<i>%s</i>" % t for t in tags)
        cards.append(
            '      <a class="b2b-card" href="%s">\n'
            '        <span class="b2b-k">%s</span>\n'
            '        <b class="b2b-t">%s</b>\n'
            '        <span class="b2b-d">%s</span>\n'
            '        <span class="b2b-tags">%s</span>\n'
            '        <span class="b2b-go">%s →</span>\n'
            '      </a>' % (href, kicker, title, desc, tag_html, c["go"])
        )
    return (
        '\n    <!-- IB:B2B-DESK -->\n'
        '    <section class="b2b-desk" aria-labelledby="b2b-desk-title">\n'
        '      <div class="b2b-desk-head">\n'
        '        <div>\n'
        '          <span class="kicker">B2B DESK</span>\n'
        '          <h2 id="b2b-desk-title">%s</h2>\n'
        '        </div>\n'
        '        <p>%s</p>\n'
        '      </div>\n'
        '      <div class="b2b-grid">\n'
        '%s\n'
        '      </div>\n'
        '    </section>\n'
        '    <!-- /IB:B2B-DESK -->\n' % (c["title"], c["lead"], "\n".join(cards))
    )


def quote_block(lang, indent):
    c = CARDS[lang]
    pad = " " * indent
    lines = [
        "",
        "%s<!-- IB:B2B-QUOTE -->" % pad,
        '%s<section class="b2b-quote" aria-labelledby="b2b-quote-h">' % pad,
        '%s  <div class="b2b-quote-in">' % pad,
        "%s    <div>" % pad,
        '%s      <span class="kicker">%s</span>' % (pad, c["q_kicker"]),
        '%s      <h2 id="b2b-quote-h">%s</h2>' % (pad, c["q_title"]),
        "%s      <p>%s</p>" % (pad, c["q_desc"]),
        "%s    </div>" % pad,
        '%s    <div class="b2b-quote-acts">' % pad,
        '%s      <a class="btn btn-accent" href="freight.html#freight-quote">%s</a>' % (pad, c["q_btn1"]),
        '%s      <a class="btn btn-ghost" href="contact.html">%s</a>' % (pad, c["q_btn2"]),
        "%s    </div>" % pad,
        "%s  </div>" % pad,
        "%s</section>" % pad,
        "%s<!-- /IB:B2B-QUOTE -->" % pad,
        "",
    ]
    return "\n".join(lines)


def add_css(path, prefix):
    s = io.open(path, encoding="utf-8").read()
    if "b2b.css" in s:
        return False
    m = re.search(r'[ \t]*<link rel="stylesheet" href="%sassets/css/style\.css\?v=[^"]+">\n' % re.escape(prefix), s)
    if not m:
        raise SystemExit("style.css link not found in %s" % path)
    tag = '<link rel="stylesheet" href="%sassets/css/b2b.css?v=%s">\n' % (prefix, CSS_VER)
    s = s[:m.end()] + tag + s[m.end():]
    io.open(path, "w", encoding="utf-8").write(s)
    return True


def add_desk(path, lang):
    s = io.open(path, encoding="utf-8").read()
    if "IB:B2B-DESK" in s:
        return False
    m = re.search(r'[ \t]*<section class="hero" id="hero"[^>]*></section>\n', s)
    if not m:
        raise SystemExit("hero line not found in %s" % path)
    s = s[:m.end()] + desk_block(lang) + s[m.end():]
    io.open(path, "w", encoding="utf-8").write(s)
    return True


def add_quote(path, lang, anchor, indent):
    s = io.open(path, encoding="utf-8").read()
    if "IB:B2B-QUOTE" in s:
        return False
    idx = s.find(anchor)
    if idx < 0 or s.find(anchor, idx + 1) >= 0:
        raise SystemExit("anchor %r not unique/found in %s" % (anchor, path))
    # anchor가 놓인 줄의 시작으로 이동
    line_start = s.rfind("\n", 0, idx) + 1
    s = s[:line_start] + quote_block(lang, indent).lstrip("\n") + "\n" + s[line_start:]
    io.open(path, "w", encoding="utf-8").write(s)
    return True


def main():
    report = []
    homes = [("index.html", "ko", ""), ("en/index.html", "en", "../"),
             ("zh/index.html", "zh", "../"), ("ja/index.html", "ja", "../")]
    for path, lang, prefix in homes:
        p = os.path.join(ROOT, path)
        css = add_css(p, prefix)
        desk = add_desk(p, lang)
        report.append("%s css=%s desk=%s" % (path, css, desk))

    calcs = [("sourcing.html", "ko", ""), ("en/sourcing.html", "en", "../"),
             ("zh/sourcing.html", "zh", "../"), ("ja/sourcing.html", "ja", "../"),
             ("mfg-cost.html", "ko", ""), ("en/mfg-cost.html", "en", "../"),
             ("zh/mfg-cost.html", "zh", "../"), ("ja/mfg-cost.html", "ja", "../"),
             ("margin-kr.html", "ko", ""), ("en/margin-kr.html", "en", "../"),
             ("zh/margin-kr.html", "zh", "../"), ("ja/margin-kr.html", "ja", "../")]
    anchors = {
        "sourcing": ('<section class="sc-how"', 4),
        "mfg-cost": ('<details class="mf-src" id="srcBox">', 2),
        "margin-kr": ('<section class="mg-cta"', 4),
    }
    for path, lang, prefix in calcs:
        stem = os.path.basename(path).replace(".html", "")
        anchor, indent = anchors[stem]
        p = os.path.join(ROOT, path)
        css = add_css(p, prefix)
        q = add_quote(p, lang, anchor, indent)
        report.append("%s css=%s quote=%s" % (path, css, q))

    print("\n".join(report))


if __name__ == "__main__":
    main()
