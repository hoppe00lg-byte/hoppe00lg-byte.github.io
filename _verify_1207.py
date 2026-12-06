import os, re, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath('.')
PORT=8792
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
socketserver.TCPServer.allow_reuse_address=True
httpd=socketserver.TCPServer(("127.0.0.1",PORT),functools.partial(H,directory=ROOT))
threading.Thread(target=httpd.serve_forever,daemon=True).start()
AID="industry-daily-12-20261207"
LANGS=[("ko","/a/"),("en","/en/a/"),("zh","/zh/a/"),("ja","/ja/a/")]
HANG=re.compile(r'[가-힣]')
BAD=["이종근","윈스메이드","백석동","비엠인터내셔날"]
with sync_playwright() as p:
    b=p.chromium.launch()
    for lang,pre in LANGS:
        ctx=b.new_context(viewport={"width":1280,"height":1000})
        pg=ctx.new_page()
        pg.goto(f"http://127.0.0.1:{PORT}{pre}{AID}.html",wait_until="networkidle")
        pg.wait_for_selector(".cn-wrap",timeout=15000)
        txt=pg.inner_text("body")
        cards=pg.eval_on_selector_all(".cn-wrap .cn-card","e=>e.length")
        inds=pg.eval_on_selector_all(".cn-strip .cn-ind","e=>e.length")
        h2=pg.eval_on_selector_all("article h2, .article-body h2","e=>e.length")
        hang=len(HANG.findall(txt))
        bad={w:txt.count(w) for w in BAD if w in txt}
        print(lang,"cards",cards,"inds",inds,"h2",h2,"hangul",hang,"pii",bad,"len",len(txt))
        if hang:
            # show context of first Hangul occurrences
            idx=[m.start() for m in HANG.finditer(txt)][:5]
            for i in idx: print("   ...",txt[max(0,i-40):i+40].replace("\n"," "))
        ctx.close()
    b.close()
httpd.shutdown()
