from playwright.sync_api import sync_playwright
for url in ("https://insightbriefnews.com/a/industry-daily-12-20261207.html","https://insightbriefnews.com/a/industry-daily-12-20261206.html"):
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":1100,"height":900})
        pg.goto(url,wait_until="networkidle",timeout=45000); pg.wait_for_selector(".cn-wrap",timeout=20000)
        t=pg.inner_text("article")
        print(url.split('/')[-1], "pipes:",t.count("|"), "quote-lines:",t.count("— "), "tables",len(pg.query_selector_all("a1 table")),"bq",len(pg.query_selector_all("article blockquote")))
        i=t.find("| 지표")
        if i<0: i=t.find("| Gauge")
        if i<0: i=t.find("| 指标")
        print(repr(t[i-60:i+260]) if i>=0 else "no pipe block")
        b.close()
