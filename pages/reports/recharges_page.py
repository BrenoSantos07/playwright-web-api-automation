"""Reports — Recargas."""
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class RechargesReportPage(BasePage):
    URL = routes.REPORT_RECHARGES

    def goto(self, path=None) -> None:
        super().goto(path or self.URL)

    def assert_page_loaded(self, title_text=None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator("body")).to_be_visible(timeout=10000)

    def assert_table_visible(self) -> None:
        expect(
            self.page.locator("mat-table, table, mat-list").first
        ).to_be_visible(timeout=8000)
