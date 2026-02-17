from pages.base_page import BasePage

class LoginPage(BasePage):

    _USERNAME = "input[name='username']"
    _PASSWORD = "input[name='password']"
    _SUBMIT = "button[type='submit']"

    def login(self, username, password):
        self.page.fill(self._USERNAME, username)
        self.page.fill(self._PASSWORD, password)
        self.page.click(self._SUBMIT)