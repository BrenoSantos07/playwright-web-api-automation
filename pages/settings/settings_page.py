"""Settings — Modelos de Veículo e Senha."""
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class VehicleModelsSettingsPage(BasePage):
    URL = routes.SETTINGS_VEHICLE_MODELS

    def goto(self, path=None) -> None:
        super().goto(path or self.URL)

    def assert_page_loaded(self, title_text=None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator("body")).to_be_visible(timeout=10000)

    def assert_fab_visible(self) -> None:
        self.assert_fab_button_visible()

    def open_create_modal(self) -> None:
        self.click_fab_add()
        self.page.wait_for_timeout(1000)

    def assert_create_modal_open(self) -> None:
        """Verifica que a criação abriu: modal/dialog ou navegação para .../new."""
        dialog = self.page.locator("mat-dialog-container, .cdk-dialog-container")
        if dialog.count() > 0 and dialog.first.is_visible():
            return
        assert "/new" in self.page.url or "/create" in self.page.url, (
            f"Criacao nao abriu modal nem navegou para tela de novo registro. URL: {self.page.url}"
        )

    def close_create_modal(self) -> None:
        if "/new" in self.page.url:
            self.page.go_back()
            self.page.wait_for_load_state("networkidle")
        else:
            self.close_modal()


class PasswordSettingsPage(BasePage):
    URL = routes.SETTINGS_PASSWORD

    def goto(self, path=None) -> None:
        super().goto(path or self.URL)

    def assert_page_loaded(self, title_text=None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator("body")).to_be_visible(timeout=10000)

    def assert_form_visible(self) -> None:
        expect(
            self.page.locator("input[type='password'], form").first
        ).to_be_visible(timeout=8000)
