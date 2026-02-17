from playwright.sync_api import sync_playwright

def test_first():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page= browser.new_page()
        page.goto("https://google.com")
        page.fill("input[id='input']", "Playrigth Python")
        page.keyboard.press("Enter")
        page.wait_for_timeout(2000)
        browser.close()
