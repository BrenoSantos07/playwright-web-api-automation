"""
Test 03 — Painel de Controle > Carregadores
Verifica lista de carregadores, filtros, e página de detalhe.
"""
import pytest
from playwright.sync_api import Page, expect
from pages.control_panel.chargers_page import ControlPanelChargersPage


@pytest.mark.smoke
class TestControlPanelChargers:

    def test_page_loads_with_title(self, page: Page):
        """Página Todos os carregadores deve carregar."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.assert_page_loaded()

    def test_charger_list_has_items(self, page: Page):
        """Lista deve ter pelo menos 1 carregador."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        count = cp.get_charger_count()
        assert count >= 1, f"Esperado ao menos 1 carregador, encontrado {count}"

    def test_charger_shows_operation_name(self, page: Page):
        """Cada item da lista deve mostrar o nome da operação."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        row = page.locator("mat-row.clickable-row").first
        expect(row).to_be_visible(timeout=10000)
        assert row.inner_text().strip(), "Primeira linha do Painel de Controle nao mostra texto (operacao esperada na 1a coluna)."

    def test_toolbar_search_visible(self, page: Page):
        """Ícone de busca deve estar visível na toolbar."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        expect(page.locator("mat-icon:has-text('search'), button[aria-label='search']").first).to_be_visible()

    def test_click_charger_opens_detail(self, page: Page):
        """Clicar em um carregador deve abrir a página de detalhe."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.click_first_charger()
        cp.assert_detail_page_loaded()

    def test_detail_has_get_config_button(self, page: Page):
        """Detalhe do carregador deve ter botão GET CONFIG."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.click_first_charger()
        expect(page.locator("button:has-text('GET CONFIG')")).to_be_visible()

    def test_detail_has_set_config_button(self, page: Page):
        """Detalhe do carregador deve ter botão SET CONFIG."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.click_first_charger()
        expect(page.locator("button:has-text('SET CONFIG')")).to_be_visible()

    def test_detail_has_soft_reset_button(self, page: Page):
        """Detalhe do carregador deve ter botão SOFT RESET."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.click_first_charger()
        expect(page.locator("button:has-text('SOFT RESET')")).to_be_visible()

    def test_detail_has_hard_reset_button(self, page: Page):
        """Detalhe do carregador deve ter botão HARD RESET."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.click_first_charger()
        expect(page.locator("button:has-text('HARD RESET')")).to_be_visible()

    def test_detail_has_charger_info(self, page: Page):
        """Detalhe deve mostrar informações: serial, firmware, energia."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.click_first_charger()
        cp.assert_detail_has_info()

    def test_detail_has_last_communication(self, page: Page):
        """Detalhe deve mostrar data/hora da última comunicação."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.click_first_charger()
        expect(page.locator("text=Última comunicação").first).to_be_visible()

    def test_detail_has_connector_info(self, page: Page):
        """Detalhe deve mostrar informações do conector (tomada)."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.click_first_charger()
        # Conectores aparecem na parte inferior
        connector = page.locator("text=AC_TYPE").or_(page.locator("text=DC_TYPE")).or_(page.locator("text=CCS1"))
        expect(connector.first).to_be_visible(timeout=5000)

    def test_detail_back_returns_to_list(self, page: Page):
        """Botão voltar deve retornar para a lista de carregadores."""
        cp = ControlPanelChargersPage(page)
        cp.goto_control_panel()
        cp.click_first_charger()
        cp.click_back_to_list()
        cp.assert_page_loaded()
