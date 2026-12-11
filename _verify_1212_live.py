import re
from playwright.sync_api import sync_playwright
AID="industry-daily-12-20261212"
L=[("ko",""),("en","en/"),("zh","zh/"),("ja","ja/")]
PII=["이종근","윈스메이드","백석동","비엠인터내셔날"]
with sync_playwright() as p:
    b=p.chromium.launch()
    for lang,pre in L:
        u=f"https://insightbriefnews.com/{pre}a/{AID}.html"
        pg=b.new_page(viewport={"width":390,"height":844})
        r=pg.goto(u,wait_until="networkidle")
        t=pg.inner_text("body")
        cards=pg.locator(".cn-card").count()
        sw=pg.evaluate("[window.innerWidth, document.documentElement.scrollWidth]")
        print(lang, r.status, "cards",cards, "hangul",len(re.findall(r"[가-힣]",t)), "pii",[w for w in PII if w in t], "w/scrollW",sw)
        pg.close()
    b.close()
