# components/personal_details.py

from pages.base_page import BasePage
from playwright.sync_api import Locator

class PersonalDetailsComponent(BasePage):

    # ---------- TEXT INPUTS ----------
    def _first_name(self) -> Locator:
        return self.page.get_by_label("First Name")

    def _middle_name(self) -> Locator:
        return self.page.get_by_label("Middle Name")

    def _last_name(self) -> Locator:
        return self.page.get_by_label("Last Name")

    def _employee_id(self) -> Locator:
        return self.page.get_by_label("Employee Id")

    def _other_id(self) -> Locator:
        return self.page.get_by_label("Other Id")

    def _license_number(self) -> Locator:
        return self.page.get_by_label("Driver's License Number")

    def _license_expiry(self) -> Locator:
        return self.page.get_by_placeholder("yyyy-mm-dd")

    def _nickname(self) -> Locator:
        return self.page.get_by_label("Nickname")

    def _birth_date(self) -> Locator:
        return self.page.get_by_placeholder("yyyy-mm-dd")


    # ---------- DROPDOWNS ----------
    def _nationality_dropdown(self) -> Locator:
        return self.page.locator("div.oxd-select-text:has-text('Nationality') i.oxd-icon")

    def _marital_status_dropdown(self) -> Locator:
        return self.page.locator("div.oxd-select-text:has-text('Marital Status') i.oxd-icon")

    # ---------- ACTIONS ----------
    def fill_first_name(self, value: str):
        self._first_name().fill(value)

    def fill_middle_name(self, value: str):
        self._middle_name().fill(value)

    def fill_last_name(self, value: str):
        self._last_name().fill(value)

    def fill_employee_id(self, value: str):
        self._employee_id().fill(value)

    def fill_other_id(self, value: str):
        self._other_id().fill(value)

    def fill_license_number(self, value: str):
        self._license_number().fill(value)

    def fill_license_expiry(self, value: str):
        self._license_expiry().fill(value)

    def fill_nickname(self, value: str):
        self._nickname().fill(value)

    def set_birth_date(self, date: str):
        self._birth_date().fill(date)


    # ---------- DROPDOWN ACTIONS ----------
    def select_nationality(self, value: str):
        dropdown = self._nationality_dropdown()
        dropdown.wait_for(state="visible")
        dropdown.click()
        self.page.get_by_role("option", name=value).click()

    def select_marital_status(self, value: str):
        dropdown = self._marital_status_dropdown()
        dropdown.wait_for(state="visible")
        dropdown.click()
        self.page.get_by_role("option", name=value).click()

    # ---------- SAVE ----------
    def save(self):
        self.page.get_by_role("button", name="Save").click()
