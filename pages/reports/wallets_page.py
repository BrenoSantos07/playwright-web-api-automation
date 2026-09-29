"""Reports — Carteiras."""
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class WalletsReportPage(BasePage):
    URL = routes.REPORT_WALLETS

    TABLE_COLS = ["text=ID", "text=Usuário", "text=E-mail", "text=Valor", "text=Data"]

    def goto(self, path=None) -> None:
        super().goto(path or self.URL)

    def assert_page_loaded(self, title_text=None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator("body")).to_be_visible(timeout=10000)

    def assert_table_columns_visible(self) -> None:
        for col in self.TABLE_COLS:
            expect(self.page.locator(col).first).to_be_visible()

    def get_row_count(self) -> int:
        return self.page.locator("mat-row, tr.mat-row, mat-list-item").count()

    def click_row_menu(self, row_index: int = 0) -> None:
        self.page.locator("mat-icon:has-text('more_vert')").nth(row_index).click()
        self.page.wait_for_timeout(500)
