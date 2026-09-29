"""Login Page — tela de login.

O login completo com MFA usado pela suite fica em conftest.py (do_login),
que roda uma vez por sessao autenticada. Esta classe cobre so a validacao
da propria tela de login (tests/test_01_auth.py).
"""
import re
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class LoginPage(BasePage):
    URL = routes.LOGIN

    PASSWORD_INPUT = "input[type='password']"
    LOGIN_BUTTON = "button:has-text('ENTRAR'), button:has-text('Entrar')"

    def goto_login(self) -> None:
        self.goto(self.URL)

    def fill_email(self, email: str) -> None:
        """O campo de login e rotulado 'Usuario', sem type/placeholder de email."""
        self.page.get_by_label(re.compile(r"Usu.rio \*")).fill(email)

    def fill_password(self, password: str) -> None:
        self.page.locator(self.PASSWORD_INPUT).fill(password)

    def click_login(self) -> None:
        self.page.locator(self.LOGIN_BUTTON).click()
        self.page.wait_for_load_state("networkidle")

    def assert_on_login_page(self) -> None:
        expect(self.page.locator("text=Faça seu login")).to_be_visible()
