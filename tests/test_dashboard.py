from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_dashboard(page):
    login_page = LoginPage(page)
    login_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    login_page.login("Admin", "admin123")

    dashboard = DashboardPage(page)
    assert dashboard.is_loaded()
