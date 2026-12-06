import re
from playwright.sync_api import sync_playwright
AID="industry-daily-12-20261207"
BASE="https://insightbriefnews.com"
LANGS=[("ko","/a/"),("en","/en/a/"),("zh","/zh/a/"),("ja","/ja/a/")]
HANG=re.compile(r'[가-힣]')
BAD=["이종근","윈스메이드","백석동","비엠인터내셔날"]
with sync_playwright() as p:
    b=p.chromium.launch()
    for lang,pre in LANGS:
        ctx=b.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
        pg=ctx.new_page()
        r=pg.goto(f"{BASE}{pre}{AID}.html",wait_until="networkidle",timeout=45000)
        pg.wait_for_selector(".cn-wrap",timeout=20000)
        txt=pg.inner_text("body")
        cards=pg.eval_on_selector_all(".cn-wrap .cn-card","e=>e.length")
        inds=pg.eval_on_selector_all(".cn-strip .cn-ind","e=>e.length")
        ov=pg.evaluate("()=>({docW:document.documentElement.clientWidth,scrollW:document.documentElement.scrollWidth,cardsOutside:[...document.querySelectorAll('.cn-card')].filter(c=>c.getBoundingClientRect().right>document.querySelector('.cn-wrap').getBoundingClientRect().right+1).length})")
        imgs=pg.eval_on_selector_all("img","els=>els.filter(i=>i.naturalWidth===0 && i.getAttribute('src') && !i.getAttribute('src').startsWith('data:')).map(i=>i.getAttribute('src')).slice(0,5)")
        print(lang,r.status,"cards",cards,"inds",inds,"hangul",len(HANG.findall(txt)),"pii",[w for w in BAD if w in txt],"ov",ov,"brokenImg",imgs)
        ctx.close()
    b.close()
