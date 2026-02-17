from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.my_info_page import MyInfoPage

def test_my_info_page(page):
    login = LoginPage(page)
    login.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    login.login("Admin", "admin123")

    dashboard = DashboardPage(page)
    dashboard.is_loaded()
    dashboard.go_to_my_info()

    my_info = MyInfoPage(page)
    my_info.is_loaded()
    my_info.open_personal_details()

    personal = my_info.personal_details()
    personal.fill_first_name("Turpal")
    personal.fill_middle_name("Inveron")
    personal.fill_last_name("Pojizni")
    personal.save()
