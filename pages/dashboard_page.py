from pages.base_page import BasePage
from playwright.sync_api import Locator

class DashboardPage(BasePage):

    HEADER = "h6.oxd-text.oxd-text--h6.oxd-topbar-header-breadcrumb-module"
    MY_INFO = "a[href='/web/index.php/pim/viewMyDetails']"

    def is_loaded(self):
        header: Locator = self.page.locator(self.HEADER)
        header.wait_for()
        return True


    def go_to_my_info(self):
        self.click(self.MY_INFO)
