from playwright.sync_api import expect


class LoginPage:
    def __init__(self, page):
        self.page = page

    def login(self, page,  username, password):
        self.page.goto(
            "https://practicetestautomation.com/practice-test-login/")
        page.get_by_role("textbox", name="Username").click()
        page.get_by_role("textbox", name="Username").fill(username)
        page.get_by_role("textbox", name="Username").press("Enter")
        page.get_by_role("textbox", name="Password").click()
        page.get_by_role("textbox", name="Password").fill(password)
        page.get_by_role("textbox", name="Password").press("Enter")
        page.get_by_role("button", name="Submit").click()

    def verify_valid_login(self, page):
        url = "https://practicetestautomation.com/logged-in-successfully/"
        expect(page).to_have_url(url)
        expect(page.get_by_role(
            "heading", name="Logged In Successfully")).to_be_visible()
        expect(page.get_by_text("Congratulations student. You")).to_be_visible()
        page.get_by_role("link", name="Log out").click()

    def verify_invalid_login(self, page, expected_error):
            expect(page.locator("#error")).to_be_visible()
            expect(page.locator("#error")).to_have_text(expected_error)
