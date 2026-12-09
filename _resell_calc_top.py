# -*- coding: utf-8 -*-
"""resell.html(4개국어) — 계산기를 히어로 바로 아래로 올리고, 프로모션은 목록 뒤로 보냅니다.

바꾸는 순서
  전:  히어로 → B2B 프로모 → 주간 PDF 프로모 → [섹션탭 + 기준 + 상품/명품/카드 목록] → 계산기 → 스토어 CTA → 읽는 법…
  후:  히어로 → 계산기 → [섹션탭 + 기준 + 목록] → 스토어 CTA → B2B 프로모 → 주간 PDF 프로모 → 읽는 법…

같이 고치는 것
  · body class="rs-page"            (모바일 고정 바 1겹 규칙을 이 페이지에만 적용)
  · #rs-picks → #rs-goods           (실제로 없는 앵커였습니다)
  · 섹션탭 04 계산기 → ↑ 계산기      (계산기가 위로 올라갔으므로)
  · resell.css / resell.js 캐시 버전 갱신
"""
import re
import sys

FILES = ['resell.html', 'en/resell.html', 'zh/resell.html', 'ja/resell.html']

CSS_OLD = 'assets/css/resell.css?v=20261126a'
CSS_NEW = 'assets/css/resell.css?v=20261209e'
JS_OLD = 'assets/js/resell.js?v=20261128d'
JS_NEW = 'assets/js/resell.js?v=20261209e'

PRIVACY = {
    'resell.html': (
        '<p><b>개인정보</b> — 입력한 금액과 선택값은 브라우저 안에서만 계산에 쓰이고 서버로 전송되거나 저장되지 않습니다. 새로고침하면 모두 사라집니다. 회원가입도, 쿠키에 값을 남기는 일도 없습니다.</p>',
        '<p><b>개인정보</b> — 입력한 금액과 선택값은 브라우저 안에서만 계산에 쓰이고 서버로 전송되거나 저장되지 않습니다. 새로고침하면 모두 사라집니다. 회원가입도, 쿠키에 값을 남기는 일도 없습니다. 다만 계산이 실제로 이뤄졌는지 알기 위해 계산기 종류와 결과의 방향(흑자·적자), 마진율 구간만 익명 통계로 집계하며, 금액은 보내지 않습니다.</p>'
    ),
    'en/resell.html': (
        '<p><b>Privacy</b> — The amounts and choices you enter are used only for the calculation inside your browser; nothing is sent to or stored on a server. Reloading clears everything. There is no sign-up and no value is kept in cookies.</p>',
        '<p><b>Privacy</b> — The amounts and choices you enter are used only for the calculation inside your browser; nothing is sent to or stored on a server. Reloading clears everything. There is no sign-up and no value is kept in cookies. To see whether the calculator is actually used, we count anonymous totals only — which calculator, whether the result was a profit or a loss, and the margin band. No amounts are sent.</p>'
    ),
    'zh/resell.html': (
        '<p><b>个人信息</b> — 输入的金额与选项只在浏览器内用于计算，不会发送到服务器，也不会保存。刷新后全部消失。无需注册，也不会在 Cookie 中留下任何值。</p>',
        '<p><b>个人信息</b> — 输入的金额与选项只在浏览器内用于计算，不会发送到服务器，也不会保存。刷新后全部消失。无需注册，也不会在 Cookie 中留下任何值。为确认计算器是否被实际使用，我们只统计匿名数据：计算器类型、结果是盈利还是亏损、以及利润率区间，不发送任何金额。</p>'
    ),
    'ja/resell.html': (
        '<p><b>個人情報</b> — 入力した金額と選択はブラウザ内の計算にだけ使われ、サーバーへ送信したり保存したりしません。再読み込みするとすべて消えます。会員登録も、Cookie に値を残すこともありません。</p>',
        '<p><b>個人情報</b> — 入力した金額と選択はブラウザ内の計算にだけ使われ、サーバーへ送信したり保存したりしません。再読み込みするとすべて消えます。会員登録も、Cookie に値を残すこともありません。計算機が実際に使われたかを見るため、計算機の種類・結果が黒字か赤字か・利益率の区分だけを匿名で集計しており、金額は送信しません。</p>'
    ),
}


def one(path, dry=False):
    s = open(path, encoding='utf-8').read()
    orig = s
    if '<!-- IB:RESELL-CALC-TOP -->' in s:
        print('SKIP (already reordered)', path)
        return False

    i_head_end = s.index('<aside class="ib-promo ib-promo--b2b"')
    i_sections = s.index('<!-- IB:RESELL-SECTIONS')
    i_sections_end = s.index('<!-- /IB:RESELL-SECTIONS -->') + len('<!-- /IB:RESELL-SECTIONS -->')
    i_calc = s.index('<span id="rs-calc"')
    i_how = s.index('<section class="rs-how"')
    # 스토어 CTA는 한국어판에만 있습니다(외국어판은 계산기 다음이 곧 읽는 법).
    i_shop = s.find('<!-- IB:SHOP-CTA', i_calc)
    if i_shop < 0 or i_shop > i_how:
        i_shop = i_how
    assert i_head_end < i_sections < i_sections_end < i_calc < i_shop <= i_how, path

    head = s[:i_head_end]
    promos = s[i_head_end:i_sections]
    sections = s[i_sections:i_sections_end]
    calc = s[i_calc:i_shop]
    shop = s[i_shop:i_how]
    rest = s[i_how:]

    assert 'ib-promo--weekly' in promos and 'id="rs-tabs"' in calc or 'class="rs-tabs"' in calc, path

    s = (head
         + '<!-- IB:RESELL-CALC-TOP — 계산기를 히어로 바로 아래로 (상품 목록 147개 위로) -->\n    '
         + calc.strip() + '\n\n    '
         + sections.strip() + '\n\n    '
         + shop.strip() + '\n\n    '
         + promos.strip() + '\n\n    '
         + rest)

    # body class — 이 페이지에만 적용하는 모바일 고정 바 규칙
    s = s.replace('<body data-page="tool">', '<body data-page="tool" class="rs-page">', 1)

    # 없는 앵커(#rs-picks) → 실제 섹션(#rs-goods)
    s = s.replace('href="#rs-picks"', 'href="#rs-goods"')

    # 섹션탭의 계산기 항목: 04 → ↑ (계산기가 위로 이동)
    s, n = re.subn(r'(<a href="#rs-calc" class="is-calc"><b>)[^<]*(</b>)', r'\g<1>↑\g<2>', s)
    assert n == 1, (path, n)

    # 캐시 버전
    assert CSS_OLD in s and JS_OLD in s, path
    s = s.replace(CSS_OLD, CSS_NEW).replace(JS_OLD, JS_NEW)

    # 개인정보 문단 — 익명 집계 한 줄
    old, new = PRIVACY[path]
    assert old in s, ('privacy anchor missing', path)
    s = s.replace(old, new, 1)

    if not dry:
        open(path, 'w', encoding='utf-8').write(s)
    print('OK', path, len(orig), '->', len(s))
    return True


if __name__ == '__main__':
    dry = '--dry' in sys.argv
    for f in FILES:
        one(f, dry)
