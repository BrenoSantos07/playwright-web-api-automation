"""
Test 06 — Faturas
Verifica Faturas > Operações e Faturas > Estabelecimentos.
"""
import pytest
from playwright.sync_api import Page, expect
from pages.invoices.invoices_page import InvoicesOperationsPage, InvoicesEstablishmentsPage


@pytest.mark.smoke
class TestFaturasOperacoes:

    def test_page_loads(self, page: Page):
        """Faturas > Operações deve carregar."""
        p = InvoicesOperationsPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_table_visible(self, page: Page):
        """Tabela de faturas por operação deve estar visível."""
        p = InvoicesOperationsPage(page)
        p.goto()
        p.assert_table_visible()

    def test_table_columns_visible(self, page: Page):
        """Colunas: Operação, Última Fatura, Custo, Status devem estar visíveis."""
        p = InvoicesOperationsPage(page)
        p.goto()
        p.assert_table_columns_visible()

    def test_table_has_data(self, page: Page):
        """Tabela deve ter pelo menos 1 fatura."""
        p = InvoicesOperationsPage(page)
        p.goto()
        count = p.get_row_count()
        assert count >= 1, f"Esperado >= 1 linha, encontrado {count}"


@pytest.mark.smoke
class TestFaturasEstabelecimentos:

    def test_page_loads(self, page: Page):
        """Faturas > Estabelecimentos deve carregar."""
        p = InvoicesEstablishmentsPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_table_visible(self, page: Page):
        """Tabela de estabelecimentos deve estar visível."""
        p = InvoicesEstablishmentsPage(page)
        p.goto()
        p.assert_table_visible()

    def test_table_columns_visible(self, page: Page):
        """Colunas da tabela devem estar visíveis: Estabelecimento, Local, Última Fatura, Custo."""
        p = InvoicesEstablishmentsPage(page)
        p.goto()
        p.assert_table_columns_visible()

    def test_table_has_data(self, page: Page):
        """Tabela deve ter pelo menos 1 registro."""
        p = InvoicesEstablishmentsPage(page)
        p.goto()
        count = p.get_row_count()
        assert count >= 1, f"Esperado >= 1 linha, encontrado {count}"
