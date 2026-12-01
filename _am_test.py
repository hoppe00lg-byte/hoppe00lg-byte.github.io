import sys, os, json, subprocess, time, threading, http.server, socketserver
ROOT = '/workspace/work/webzine-site'
PORT = 8141

class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)
    def log_message(self, *a):
        pass

srv = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), Q)
srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()

from playwright.sync_api import sync_playwright

report = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for path, w, h, tag in [('area-marketing.html', 1440, 1100, 'ko'),
                            ('en/area-marketing.html', 1440, 1100, 'en'),
                            ('ja/area-marketing.html', 390, 900, 'ja-mobile'),
                            ('zh/area-marketing.html', 1440, 1100, 'zh')]:
        ctx = b.new_context(viewport={'width': w, 'height': h})
        pg = ctx.new_page()
        errs = []
        pg.on('console', lambda m: errs.append(m.type + ': ' + m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
        pg.goto('http://127.0.0.1:%d/%s' % (PORT, path), wait_until='networkidle', timeout=45000)
        pg.wait_for_timeout(1500)
        info = pg.evaluate("""() => {
            const r = document.querySelector('.am-rh');
            const k = [...document.querySelectorAll('.am-kpi dd')].map(x=>x.innerText.replace(/\\n/g,' | '));
            const bars = document.querySelectorAll('.am-bar').length;
            const tags = document.querySelectorAll('.am-tags span').length;
            const cal = document.querySelectorAll('.am-cal-row').length;
            const chk = document.querySelectorAll('.am-chk li').length;
            const copies = document.querySelectorAll('.am-copy p').length;
            const sel = document.getElementById('am-gu');
            return {title: document.title, head: r ? r.innerText.split('\\n').slice(0,2) : null,
                    kpi: k, bars, tags, cal, chk, copies, nopt: sel ? sel.options.length : 0,
                    h1: (document.querySelector('h1')||{}).innerText};
        }""") if tag != 'ja-mobile' else pg.evaluate("""() => ({head: (document.querySelector('.am-rh')||{}).innerText, kpi: [...document.querySelectorAll('.am-kpi dd')].map(x=>x.innerText)})""")
        info['errors'] = errs
        if tag == 'ko':
            # 마포구 + 카페
            pg.select_option('#am-gu', 'g12')
            pg.select_option('#am-ind', '4')
            pg.select_option('#am-ty', '1')
            pg.wait_for_timeout(400)
            info['mapo_cafe'] = pg.evaluate("""() => ({head: document.querySelector('.am-rh h3').innerText,
                kpi: [...document.querySelectorAll('.am-kpi dd')].map(x=>x.innerText.replace(/\\n/g,' / ')),
                lead1: document.querySelector('.am-lead').innerText,
                tags: [...document.querySelectorAll('.am-tags span')].map(x=>x.innerText),
                place: document.querySelector('[data-cp=naver]').innerText})""")
            # 다른 업종·상권유형·목표
            pg.select_option('#am-ty', '0'); pg.wait_for_timeout(300)
            info['golmok'] = pg.evaluate("() => document.querySelector('.am-kpi dd').innerText")
            pg.check('input[name="am-goal"][value="repeat"]'); pg.wait_for_timeout(300)
            info['repeat'] = pg.evaluate("() => [...document.querySelectorAll('.am-kpi dd')].map(x=>x.innerText.replace(/\\n/g,' / '))[2]")
            # 확장 지역
            pg.select_option('#am-gu', 'x2'); pg.wait_for_timeout(300)
            info['ext'] = pg.evaluate("() => document.querySelector('.am-meta').innerText")
            pg.select_option('#am-gu', 'SEOUL'); pg.wait_for_timeout(300)
            info['seoul'] = pg.evaluate("() => document.querySelector('.am-rh h3').innerText")
            pg.screenshot(path='/workspace/_area/shot_ko_top.png', full_page=False)
            # 인쇄 클릭 후 인쇄 미디어 스크린샷
            pg.click('#am-print'); pg.wait_for_timeout(600)
            pg.emulate_media(media='print')
            pg.wait_for_timeout(300)
            pg.pdf(path='/workspace/_area/area_print.pdf', format='A4')
            pg.screenshot(path='/workspace/_area/shot_ko_print.png', full_page=True)
            pg.emulate_media(media='screen')
        pg.screenshot(path='/workspace/_area/shot_%s.png' % tag, full_page=(tag == 'ja-mobile'))
        report[tag] = info
        ctx.close()
    b.close()
srv.shutdown()
print(json.dumps(report, ensure_ascii=False, indent=1))
