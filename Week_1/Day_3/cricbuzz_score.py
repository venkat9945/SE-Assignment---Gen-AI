from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    print("1. Starting Playwright")

    browser = p.chromium.launch(headless=False)
    print("2. Browser launched")

    page = browser.new_page()
    print("3. New page created")

    page.goto(
        "https://www.cricbuzz.com/",
        wait_until="domcontentloaded",
        timeout=60000
    )
    print("4. Cricbuzz opened")

    match_cards = page.locator(
        "div.shadow-sm.rounded-md.overflow-hidden"
    )

    match_cards.first.wait_for(state="visible")
    print("5. Match cards found")

    print("Total matches:", match_cards.count())

    total_matches = match_cards.count()

    for i in range(total_matches):

        match = match_cards.nth(i)

        # Extract match name
        match_name = match.locator("a[title]").first.get_attribute("title")

        # Extract all team and score information
        match_text = match.locator("a[title]").first.inner_text()

        print("\nMatch:", match_name)
        print(match_text)
        print("------------------------")



    page.screenshot(path="score.png", full_page=True)
    print("6. Screenshot saved")

    browser.close()
    print("7. Browser closed")