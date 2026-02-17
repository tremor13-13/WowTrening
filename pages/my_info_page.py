from pages.base_page import BasePage
from playwright.sync_api import Locator
from components.personal_details import PersonalDetailsComponent

class MyInfoPage(BasePage):
    _HEADER = "h6.orangehrm-main-title:has-text('Personal Details')"
    _PERSONAL_DETAILS_TAB = "a[href*='viewPersonalDetails']"
    _CONTACT_DETAILS_TAB = "a[href*='viewContactDetails']"

    def personal_details(self):
        return PersonalDetailsComponent(self.page)

    def is_loaded(self):
        header: Locator = self.page.get_by_role("heading", name="Personal Details")
        header.wait_for()
        # header: Locator = self.page.locator(self._HEADER)
        # header.wait_for()
        return True
    def open_personal_details(self):
        per_det_tab: Locator = self.page.locator(self._PERSONAL_DETAILS_TAB)
        per_det_tab.click()

    def open_contact_details(self):
        open_contact_det: Locator = self.page.locator(self._CONTACT_DETAILS_TAB)
        open_contact_det.click()
