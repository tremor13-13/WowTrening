from playwright.sync_api import Page, Locator

class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, url):
        self.page.goto(url)

    def locator(self, selector) -> Locator:
        return self.page.locator(selector)

    def click(self, selector):
        self.page.click(selector)

    def fill(self, selector, text):
        self.page.fill(selector, text)

    def wait_for_url(self, url):
        self.page.wait_for_url(url)

    def screenshot(self, name="screenshot.png"):
        self.page.screenshot(path=name)
