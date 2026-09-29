"""
Test 02 — Dashboard / Home
Verifica KPI cards, gráficos, tabela de tomadas e refresh.
"""
import os
import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage

BASE_URL = os.getenv("BASE_URL", "https://example-qa-portal.example.com")


@pytest.mark.smoke
class TestHome:

    def test_home_page_loads(self, page: Page):
        """O dashboard deve carregar sem erros."""
        home = HomePage(page)
        home.goto_home()
        expect(page.locator("body")).to_be_visible()
        assert "/analytics/home" in page.url

    def test_kpi_custo_visible(self, page: Page):
        """KPI de Custo do mês deve estar visível."""
        home = HomePage(page)
        home.goto_home()
        expect(page.locator("text=Custo").first).to_be_visible()

    def test_kpi_consumo_visible(self, page: Page):
        """KPI de Consumo do mês deve estar visível."""
        home = HomePage(page)
        home.goto_home()
        expect(page.locator("text=Consumo").first).to_be_visible()

    def test_kpi_faturamento_visible(self, page: Page):
        """KPI de Faturamento do mês deve estar visível."""
        home = HomePage(page)
        home.goto_home()
        expect(page.locator("text=Faturamento").first).to_be_visible()

    def test_chart_status_tomadas_visible(self, page: Page):
        """Gráfico de Status das Tomadas deve estar visível."""
        home = HomePage(page)
        home.goto_home()
        expect(page.locator("text=Status das Tomadas").first).to_be_visible()

    def test_table_tomadas_has_columns(self, page: Page):
        """Tabela de tomadas deve ter colunas Disponibilidade, Descrição, Status."""
        home = HomePage(page)
        home.goto_home()
        expect(page.locator("text=Disponibilidade").first).to_be_visible()
        expect(page.locator("text=Descrição da Tomada").first).to_be_visible()
        expect(page.locator("text=Status").first).to_be_visible()

    def test_sidebar_menu_visible(self, page: Page):
        """O menu lateral com as seções principais deve estar visível."""
        home = HomePage(page)
        home.goto_home()
        expect(page.locator("text=Home").first).to_be_visible()
        expect(page.locator("text=Painel De Controle").first).to_be_visible()
        expect(page.locator("text=Relatórios").first).to_be_visible()
        expect(page.locator("text=Analytics").first).to_be_visible()
        expect(page.locator("text=Faturas").first).to_be_visible()
        expect(page.locator("text=Cadastros").first).to_be_visible()

    def test_user_profile_visible(self, page: Page):
        """O perfil do usuário deve aparecer na sidebar."""
        home = HomePage(page)
        home.goto_home()
        profile_name = page.locator("mat-icon:has-text('person')").locator(
            "xpath=following-sibling::*[1]"
        )
        expect(profile_name).to_be_visible()

    def test_comparacao_mes_anterior(self, page: Page):
        """KPI cards devem exibir comparação com o mês anterior."""
        home = HomePage(page)
        home.goto_home()
        expect(page.locator("text=vs mês anterior").first).to_be_visible()

    def test_toolbar_icons_visible(self, page: Page):
        """Toolbar deve ter ícones de ação (refresh, etc.)."""
        home = HomePage(page)
        home.goto_home()
        expect(page.locator("mat-icon:has-text('refresh')").first).to_be_visible()
