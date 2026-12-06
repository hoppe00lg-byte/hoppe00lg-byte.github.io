from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={"width":1100,"height":1000})
    pg=ctx.new_page(); pg.goto("https://insightbriefnews.com/a/industry-daily-12-20261207.html",wait_until="networkidle",timeout=45000)
    pg.wait_for_selector(".cn-wrap",timeout=20000)
    el=pg.query_selector("article")
    print("tables",len(pg.query_selector_all("article table")),"blockquote",len(pg.query_selector_all("article blockquote")))
    # scroll to table
    t=pg.query_selector("article table")
    if t:
        t.scroll_into_view_if_needed(); pg.wait_for_timeout(600); pg.screenshot(path="/workspace/screenshots/brief-daily-12/ko-table-1207.png")
    q=pg.query_selector("article blockquote")
    if q:
        q.scroll_into_view_if_needed(); pg.wait_for_timeout(600); pg.screenshot(path="/workspace/screenshots/brief-daily-12/ko-quote-1207.png")
    b.close()
