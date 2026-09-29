"""Faturas — Operações e Estabelecimentos."""
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class InvoicesOperationsPage(BasePage):
    """Faturas > Operações: lista de faturas por operação (Operação, Última Fatura, Custo, Status)."""

    URL = routes.INVOICES_OPERATIONS
    TABLE_COLS = ["text=Operação", "text=Última Fatura", "text=Custo", "text=Status"]

    def goto(self, path=None) -> None:
        super().goto(path or self.URL)

    def assert_page_loaded(self, title_text=None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator("body")).to_be_visible(timeout=10000)

    def assert_table_visible(self) -> None:
        expect(self.page.locator("mat-table, table, mat-list").first).to_be_visible()

    def assert_table_columns_visible(self) -> None:
        for col in self.TABLE_COLS:
            expect(self.page.locator(col).first).to_be_visible()

    def get_row_count(self) -> int:
        return self.page.locator("mat-row, tr.mat-row, mat-list-item").count()


class InvoicesEstablishmentsPage(BasePage):
    URL = routes.INVOICES_ESTABLISHMENTS

    TABLE_COLS = ["text=Estabelecimento", "text=Local", "text=Última Fatura", "text=Custo"]

    def goto(self, path=None) -> None:
        super().goto(path or self.URL)

    def assert_page_loaded(self, title_text=None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator("body")).to_be_visible(timeout=10000)

    def assert_table_visible(self) -> None:
        expect(self.page.locator("mat-table, table, mat-list").first).to_be_visible()

    def assert_table_columns_visible(self) -> None:
        for col in self.TABLE_COLS:
            expect(self.page.locator(col).first).to_be_visible()

    def get_row_count(self) -> int:
        return self.page.locator("mat-row, tr.mat-row, mat-list-item").count()
