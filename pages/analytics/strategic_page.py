"""Analytics — Estratégico (dashboards nativos, substituem o antigo embed Power BI)."""
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class StrategicAnalyticsPage(BasePage):
    URL = routes.ANALYTICS_STRATEGIC

    # (indice da aba na barra superior, rotulo para relatorio/ids de teste)
    TABS = [
        (0, "Dash Carteira"),
        (1, "Custos"),
        (2, "Consolidado"),
        (3, "Carregadores Ativos"),
        (4, "Usuários Registrados"),
    ]

    def goto(self, path=None) -> None:
        super().goto(path or self.URL)

    def assert_page_loaded(self, title_text=None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator("[role='tab']").first).to_be_visible(timeout=15000)

    def click_tab(self, tab_index: int) -> None:
        self.page.locator("[role='tab']").nth(tab_index).click()
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(1000)
