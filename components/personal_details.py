from pages.base_page import BasePage
from playwright.sync_api import Locator

class PersonalDetailsComponent(BasePage):
    _FIRST_NAME = "input[name='firstName']"
    _MIDDLE_NAME = "input[name='middleName']"
    _LAST_NAME = "input[name='lastName']"
    _EMPLOYEE_ID = "input[name='employeeId']"
    _OTHER_ID = "input[name='otherId']"
    _LICENSE_NUMBER = "input[name='licenseNumber']"
    _LICENSE_EXPIRY = "input[placeholder='yyyy-mm-dd']"
    _SAVE_BUTTON = "button[type='submit']"

    def fill_first_name(self, value: str):
        self.fill(self._FIRST_NAME, value)

    def fill_middle_name(self, value: str):
        self.fill(self._MIDDLE_NAME, value)

    def fill_last_name(self, value: str):
        self.fill(self._LAST_NAME, value)

    def fill_employee_id(self, value: str):
        self.fill(self._EMPLOYEE_ID, value)

    def fill_other_id(self, value: str):
        self.fill(self._OTHER_ID, value)

    def fill_license_number(self, value: str):
        self.fill(self._LICENSE_NUMBER, value)

    def fill_license_expiry(self, value: str):
        self.fill(self._LICENSE_EXPIRY, value)

    def save(self):
        self.click(self._SAVE_BUTTON)