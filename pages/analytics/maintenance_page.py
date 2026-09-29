"""Analytics — Manutenção (dashboards nativos, substituem o antigo embed Power BI)."""
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class MaintenanceAnalyticsPage(BasePage):
    URL = routes.ANALYTICS_MAINTENANCE

    TABS = [
        (0, "Dashboard Executivo"),
        (1, "Indicadores de Recarga"),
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
