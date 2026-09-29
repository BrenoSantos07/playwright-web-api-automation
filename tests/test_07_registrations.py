"""
Test 07 — Cadastros
Verifica Operações, Estabelecimentos, Carregadores, Veículos, Usuários,
Vouchers, Tarifas da Recarga e Taxas de Ociosidade.
"""
import pytest
from playwright.sync_api import Page, expect
from pages.registrations.registrations_page import (
    RegistrationsOperationsPage,
    RegistrationsEstablishmentsPage,
    RegistrationsChargersPage,
    RegistrationsVehiclesPage,
    RegistrationsUsersPage,
    RegistrationsVouchersPage,
    RegistrationsTariffsPage,
    RegistrationsIdleFeesPage,
)
from tests.support.portal_regression import assert_backend_responses_ok, capture_backend_responses


@pytest.mark.smoke
class TestCadastrosOperacoes:

    def test_page_loads(self, page: Page):
        """Cadastros > Operações deve carregar."""
        p = RegistrationsOperationsPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_fab_button_visible(self, page: Page):
        """Botão '+' deve estar visível para criar nova Operação."""
        p = RegistrationsOperationsPage(page)
        p.goto()
        p.assert_fab_visible()

    def test_toolbar_visible(self, page: Page):
        """Toolbar deve estar visível."""
        p = RegistrationsOperationsPage(page)
        p.goto()
        p.assert_toolbar_visible()

    def test_table_has_data(self, page: Page):
        """Lista deve ter pelo menos 1 operação."""
        p = RegistrationsOperationsPage(page)
        p.goto()
        p.assert_table_has_data()

    def test_create_modal_opens(self, page: Page):
        """Clicar no '+' deve abrir modal/formulário de criação."""
        p = RegistrationsOperationsPage(page)
        p.goto()
        p.open_create_modal()
        p.assert_create_modal_open()
        p.close_create_modal()

    def test_click_operation_opens_detail_without_api_errors(self, page: Page):
        """Clicar numa operacao deve abrir o detalhe sem erro de API por tras."""
        p = RegistrationsOperationsPage(page)
        p.goto()
        with capture_backend_responses(page) as responses:
            p.click_first_row()
            p.assert_detail_page_loaded()
            page.wait_for_timeout(1500)
        assert_backend_responses_ok(responses, "Cadastros - Operacoes: abrir detalhe")


@pytest.mark.smoke
class TestCadastrosEstabelecimentos:

    def test_page_loads(self, page: Page):
        """Cadastros > Estabelecimentos deve carregar."""
        p = RegistrationsEstablishmentsPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_fab_button_visible(self, page: Page):
        """Botão '+' deve estar visível."""
        p = RegistrationsEstablishmentsPage(page)
        p.goto()
        p.assert_fab_visible()

    def test_table_columns_visible(self, page: Page):
        """Colunas: Local, Carregadores, Responsável, Operação, Status devem estar visíveis."""
        p = RegistrationsEstablishmentsPage(page)
        p.goto()
        p.assert_table_columns_visible()

    def test_table_has_data(self, page: Page):
        """Tabela deve ter pelo menos 1 estabelecimento."""
        p = RegistrationsEstablishmentsPage(page)
        p.goto()
        p.assert_table_has_data()

    def test_status_dropdown_per_row(self, page: Page):
        """Status dropdown (Ativo/Inativo) deve existir por linha."""
        p = RegistrationsEstablishmentsPage(page)
        p.goto()
        expect(page.locator("text=Ativo").or_(page.locator("text=Inativo")).first).to_be_visible()

    def test_row_menu_opens(self, page: Page):
        """Estabelecimentos nao tem menu de acoes por linha: a unica acao por linha
        e o dropdown de Status (ja coberto por test_status_dropdown_per_row)."""
        pytest.skip("Cadastros - Estabelecimentos nao possui menu de linha, so o dropdown de Status.")

    def test_create_modal_opens(self, page: Page):
        """Clicar no '+' deve abrir modal de criação."""
        p = RegistrationsEstablishmentsPage(page)
        p.goto()
        p.open_create_modal()
        p.assert_create_modal_open()
        p.close_create_modal()

    def test_click_establishment_opens_detail_without_api_errors(self, page: Page):
        """Clicar num estabelecimento deve abrir o detalhe sem erro de API por tras."""
        p = RegistrationsEstablishmentsPage(page)
        p.goto()
        with capture_backend_responses(page) as responses:
            p.click_first_row()
            p.assert_detail_page_loaded()
            page.wait_for_timeout(1500)
        assert_backend_responses_ok(responses, "Cadastros - Estabelecimentos: abrir detalhe")


@pytest.mark.smoke
class TestCadastrosCarregadores:

    def test_page_loads(self, page: Page):
        """Cadastros > Carregadores deve carregar."""
        p = RegistrationsChargersPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_table_has_data(self, page: Page):
        """Lista deve ter pelo menos 1 carregador."""
        p = RegistrationsChargersPage(page)
        p.goto()
        p.assert_table_has_data()

    def test_fab_button_visible(self, page: Page):
        """Botão '+' deve estar visível."""
        p = RegistrationsChargersPage(page)
        p.goto()
        p.assert_fab_visible()

    def test_click_charger_opens_detail(self, page: Page):
        """Clicar em carregador deve abrir a pagina de detalhe sem erro de API por tras."""
        p = RegistrationsChargersPage(page)
        p.goto()
        with capture_backend_responses(page) as responses:
            p.click_first_row()
            p.assert_detail_page_loaded()
            page.wait_for_timeout(1500)
        assert_backend_responses_ok(responses, "Cadastros - Carregadores: abrir detalhe")

    def test_create_modal_opens(self, page: Page):
        """Clicar no '+' deve abrir modal de criação."""
        p = RegistrationsChargersPage(page)
        p.goto()
        p.open_create_modal()
        p.assert_create_modal_open()
        p.close_create_modal()


@pytest.mark.smoke
class TestCadastrosVeiculos:

    def test_page_loads(self, page: Page):
        """Cadastros > Veículos deve carregar."""
        p = RegistrationsVehiclesPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_table_columns_visible(self, page: Page):
        """Colunas: Versão, Fabricante, Capacidade da Bateria, Autonomia devem estar visíveis."""
        p = RegistrationsVehiclesPage(page)
        p.goto()
        p.assert_table_columns_visible()

    def test_fab_button_visible(self, page: Page):
        """Botão '+' deve estar visível."""
        p = RegistrationsVehiclesPage(page)
        p.goto()
        p.assert_fab_visible()

    def test_table_has_data(self, page: Page):
        """Tabela deve ter pelo menos 1 veículo."""
        p = RegistrationsVehiclesPage(page)
        p.goto()
        p.assert_table_has_data()

    def test_status_dropdown_per_row(self, page: Page):
        """Status dropdown por linha deve existir."""
        p = RegistrationsVehiclesPage(page)
        p.goto()
        expect(page.locator("text=Ativo").or_(page.locator("text=Inativo")).first).to_be_visible()

    def test_create_modal_opens(self, page: Page):
        """Clicar no '+' deve abrir modal de criação de veículo."""
        p = RegistrationsVehiclesPage(page)
        p.goto()
        p.open_create_modal()
        p.assert_create_modal_open()
        p.close_create_modal()

    def test_click_vehicle_opens_detail_without_api_errors(self, page: Page):
        """Clicar num veiculo deve abrir o detalhe sem erro de API por tras."""
        p = RegistrationsVehiclesPage(page)
        p.goto()
        with capture_backend_responses(page) as responses:
            p.click_first_row()
            p.assert_detail_page_loaded()
            page.wait_for_timeout(1500)
        assert_backend_responses_ok(responses, "Cadastros - Veiculos: abrir detalhe")


@pytest.mark.smoke
class TestCadastrosUsuarios:

    def test_page_loads(self, page: Page):
        """Cadastros > Usuários deve carregar."""
        p = RegistrationsUsersPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_fab_button_visible(self, page: Page):
        """Botão '+' deve estar visível."""
        p = RegistrationsUsersPage(page)
        p.goto()
        p.assert_fab_visible()

    def test_table_has_data(self, page: Page):
        """Tabela deve ter pelo menos 1 usuário."""
        p = RegistrationsUsersPage(page)
        p.goto()
        p.assert_table_has_data()


@pytest.mark.smoke
class TestCadastrosVouchers:

    def test_page_loads(self, page: Page):
        """Cadastros > Vouchers deve carregar."""
        p = RegistrationsVouchersPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_fab_button_visible(self, page: Page):
        """Botão '+' deve estar visível."""
        p = RegistrationsVouchersPage(page)
        p.goto()
        p.assert_fab_visible()

    def test_create_modal_opens(self, page: Page):
        """Clicar no '+' deve abrir modal de criação de voucher."""
        p = RegistrationsVouchersPage(page)
        p.goto()
        p.open_create_modal()
        p.assert_create_modal_open()
        p.close_create_modal()


@pytest.mark.smoke
class TestCadastrosTarifas:

    def test_page_loads(self, page: Page):
        """Cadastros > Tarifas da Recarga deve carregar."""
        p = RegistrationsTariffsPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_fab_button_visible(self, page: Page):
        """Não há botão '+' na lista de Tarifas: tarifa é editada por conta (URL especifica por
        operação, ex. /tariffs/edit/137), não criada por uma lista genérica."""
        pytest.skip("Tarifas nao tem criacao via lista generica, so edicao por conta especifica.")

    def test_create_modal_opens(self, page: Page):
        """Ver test_fab_button_visible: sem lista generica de criacao para Tarifas."""
        pytest.skip("Tarifas nao tem criacao via lista generica, so edicao por conta especifica.")


@pytest.mark.smoke
class TestCadastrosTaxasOciosidade:

    def test_page_loads(self, page: Page):
        """Cadastros > Taxas de Ociosidade deve carregar."""
        p = RegistrationsIdleFeesPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_fab_button_visible(self, page: Page):
        """Botão '+' deve estar visível."""
        p = RegistrationsIdleFeesPage(page)
        p.goto()
        p.assert_fab_visible()

    def test_create_modal_opens(self, page: Page):
        """Clicar no '+' deve abrir modal de criação de taxa de ociosidade."""
        p = RegistrationsIdleFeesPage(page)
        p.goto()
        p.open_create_modal()
        p.assert_create_modal_open()
        p.close_create_modal()
