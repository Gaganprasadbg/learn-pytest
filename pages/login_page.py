class LoginPage:
    URL = "https://www.saucedemo.com"

    def __init__(self, page):
        self.page = page
        # Locators: where things are on the page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.locator("[data-test='error']")

    # Actions: what a user can do on the page
    def open(self):
        self.page.goto(self.URL)

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
