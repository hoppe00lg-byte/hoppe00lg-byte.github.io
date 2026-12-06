from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1100,"height":1000})
    pg.goto("https://insightbriefnews.com/a/industry-daily-12-20261207.html",wait_until="networkidle",timeout=45000)
    pg.wait_for_selector("table",timeout=20000)
    t=pg.query_selector("table"); t.scroll_into_view_if_needed(); pg.wait_for_timeout(500)
    pg.screenshot(path="/workspace/screenshots/brief-daily-12/ko-table-1207.png")
    b.close()
