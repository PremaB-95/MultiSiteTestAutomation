from playwright.sync_api import sync_playwright, expect

class Registration:
    def __init__(self,page):
        self.page = page
        self.first_name_input = page.locator("#firstName")
        self.last_name_input = page.locator("#Text1")
        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.register_button = page.get_by_role("button", name="Register")
        self.cancel_link = page.get_by_role("link", name="Cancel")
        self.success_message = page.locator(
            "div.alert-success"
        )

    def register(self):
        self.page.goto("https://www.globalsqa.com/angularJs-protractor/registration-login-example/#/register")
        expect(self.page.get_by_role("heading", name="Register")).to_be_visible()

    def fill_register_fields(self, fname, lname, username, password):
        self.first_name_input.fill(fname)
        self.last_name_input.fill(lname)
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.register_button.click()

    def verify_registration(self):
        expect(self.success_message).to_be_visible()
        expect(self.success_message).to_have_text(
            "Registration successful"
        )