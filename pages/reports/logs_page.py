"""Reports — Logs."""
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class LogsReportPage(BasePage):
    URL = routes.REPORT_LOGS

    def goto(self, path=None) -> None:
        super().goto(path or self.URL)

    def assert_page_loaded(self, title_text=None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator("body")).to_be_visible(timeout=10000)

    def open_filter(self) -> None:
        self.click_filter_button()

    def assert_filter_modal_open(self) -> None:
        expect(
            self.page.locator("mat-dialog-container, .cdk-dialog-container, mat-sidenav").first
        ).to_be_visible(timeout=5000)

    def close_modal(self) -> None:
        cancel = self.page.locator("button:has-text('CANCELAR'), button:has-text('Cancelar')")
        if cancel.count() > 0 and cancel.first.is_visible():
            cancel.first.click()
        else:
            self.page.keyboard.press("Escape")
        self.page.wait_for_timeout(500)
