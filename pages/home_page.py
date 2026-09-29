"""Home Page — dashboard principal."""
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class HomePage(BasePage):
    URL = routes.HOME

    KPI_CUSTO = "text=Custo"
    KPI_CONSUMO = "text=Consumo"
    KPI_FATURAMENTO = "text=Faturamento"

    TABLE_DISPONIBILIDADE = "text=Disponibilidade"
    TABLE_DESCRICAO = "text=Descrição da Tomada"

    def goto_home(self) -> None:
        self.goto(self.URL)

    def assert_kpi_cards_visible(self) -> None:
        expect(self.page.locator(self.KPI_CUSTO).first).to_be_visible()
        expect(self.page.locator(self.KPI_CONSUMO).first).to_be_visible()
        expect(self.page.locator(self.KPI_FATURAMENTO).first).to_be_visible()

    def assert_table_visible(self) -> None:
        expect(self.page.locator(self.TABLE_DISPONIBILIDADE).first).to_be_visible()
        expect(self.page.locator(self.TABLE_DESCRICAO).first).to_be_visible()
