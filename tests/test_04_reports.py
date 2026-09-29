"""
Test 04 — Relatórios
Verifica Recargas, Logs, Carteiras.
"""
import pytest
from playwright.sync_api import Page, expect
from pages.reports.recharges_page import RechargesReportPage
from pages.reports.logs_page import LogsReportPage
from pages.reports.wallets_page import WalletsReportPage


@pytest.mark.smoke
@pytest.mark.reports
class TestRelatoriosRecargas:

    def test_page_loads(self, page: Page):
        """Relatório Recargas deve carregar."""
        rpt = RechargesReportPage(page)
        rpt.goto()
        rpt.assert_page_loaded()

    def test_table_visible(self, page: Page):
        """Tabela de recargas deve estar visível."""
        rpt = RechargesReportPage(page)
        rpt.goto()
        rpt.assert_table_visible()

    def test_toolbar_visible(self, page: Page):
        """Toolbar deve estar visível."""
        rpt = RechargesReportPage(page)
        rpt.goto()
        rpt.assert_toolbar_visible()


@pytest.mark.smoke
@pytest.mark.reports
class TestRelatoriosLogs:

    def test_page_loads(self, page: Page):
        """Relatório Logs deve carregar."""
        rpt = LogsReportPage(page)
        rpt.goto()
        rpt.assert_page_loaded()

    def test_filter_button_opens_modal(self, page: Page):
        """Botão de filtro deve abrir modal."""
        rpt = LogsReportPage(page)
        rpt.goto()
        rpt.open_filter()
        rpt.assert_filter_modal_open()
        rpt.close_modal()


@pytest.mark.smoke
@pytest.mark.reports
class TestRelatoriosCarteiras:

    def test_page_loads(self, page: Page):
        """Relatório Carteiras deve carregar."""
        rpt = WalletsReportPage(page)
        rpt.goto()
        rpt.assert_page_loaded()

    def test_table_columns_visible(self, page: Page):
        """Colunas ID, Usuário, E-mail, Valor, Data devem estar visíveis."""
        rpt = WalletsReportPage(page)
        rpt.goto()
        rpt.assert_table_columns_visible()

    def test_table_has_data(self, page: Page):
        """Tabela deve ter pelo menos 1 registro."""
        rpt = WalletsReportPage(page)
        rpt.goto()
        count = rpt.get_row_count()
        assert count >= 1, f"Esperado >= 1 linha, encontrado {count}"

    def test_row_menu_opens(self, page: Page):
        """Menu ⋮ por linha deve abrir ao clicar."""
        rpt = WalletsReportPage(page)
        rpt.goto()
        rpt.click_row_menu(0)
        expect(page.locator("[role='menu']").first).to_be_visible()
        page.keyboard.press("Escape")
