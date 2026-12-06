from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1100,"height":900})
    pg.goto("https://insightbriefnews.com/a/industry-daily-12-20261207.html",wait_until="networkidle",timeout=45000)
    pg.wait_for_selector(".cn-wrap",timeout=20000); pg.wait_for_timeout(1500)
    t=pg.inner_text("body")
    for k in ("강진혁","수급의 방향은","| 지표 |","[표]"):
        i=t.find(k); print(k,i, repr(t[max(0,i-120):i+220]) if i>=0 else "")
    print("len",len(t))
    b.close()
