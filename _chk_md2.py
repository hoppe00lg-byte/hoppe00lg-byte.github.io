from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1100,"height":900})
    pg.goto("https://insightbriefnews.com/a/industry-daily-12-20261207.html",wait_until="networkidle",timeout=45000)
    pg.wait_for_selector(".cn-wrap",timeout=20000)
    t=pg.inner_text("article")
    for k in ("강진혁","코스피 5,241.55","11월 27일 대비"):
        i=t.find(k); print(k, i, repr(t[max(0,i-200):i+200]))
    print("HTML has table?", "table" in pg.inner_html("#article-body")[:200000] if pg.query_selector("#article-body") else "no id")
    b.close()
