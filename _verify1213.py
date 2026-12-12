import re,threading,http.server,socketserver,os
from playwright.sync_api import sync_playwright
ROOT='/workspace/work/webzine-site'
os.chdir(ROOT)
H=re.compile(r'[가-힣]')
PII=['이종근','윈스메이드','백석동','비엠인터내셔날']
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=socketserver.TCPServer(('127.0.0.1',8899),Q)
threading.Thread(target=srv.serve_forever,daemon=True).start()
pages={'ko':'/a/industry-daily-12-20261213.html','en':'/en/a/industry-daily-12-20261213.html','zh':'/zh/a/industry-daily-12-20261213.html','ja':'/ja/a/industry-daily-12-20261213.html'}
with sync_playwright() as p:
    b=p.chromium.launch()
    for lang,path in pages.items():
        pg=b.new_page(viewport={'width':390,'height':900})
        pg.goto('http://127.0.0.1:8899'+path,wait_until='networkidle')
        txt=pg.inner_text('body')
        cards=pg.eval_on_selector_all('.cn-card','els=>els.length')
        hang=len(H.findall(txt))
        pii=[w for w in PII if w in txt]
        sw=pg.evaluate('document.documentElement.scrollWidth'); iw=pg.evaluate('window.innerWidth')
        print(lang,'cards',cards,'hangul',hang,'pii',pii,'scrollW',sw,'innerW',iw)
        if hang: print('  sample:',''.join(H.findall(txt))[:80])
        pg.close()
    b.close()
srv.shutdown()
