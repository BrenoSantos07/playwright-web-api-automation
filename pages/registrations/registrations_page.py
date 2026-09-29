"""Cadastros — Operações, Estabelecimentos, Carregadores, Veículos, Usuários, Vouchers, Tarifas, Taxas."""
import re
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class BaseRegistrationPage(BasePage):
    """Base para todas as páginas de Cadastro com lista + FAB + filtros."""

    URL = "/"
    TITLE_TEXT = ""

    def goto(self, path=None) -> None:
        super().goto(path or self.URL)

    def assert_page_loaded(self, title_text=None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator("body")).to_be_visible(timeout=10000)

    def assert_fab_visible(self) -> None:
        self.assert_fab_button_visible()

    def assert_table_has_data(self) -> None:
        self.assert_table_has_rows(1)

    def open_create_modal(self) -> None:
        self.click_fab_add()
        self.page.wait_for_timeout(1000)

    def assert_create_modal_open(self) -> None:
        """Verifica que a criação abriu: modal/dialog ou navegação para .../new."""
        dialog = self.page.locator(
            "mat-dialog-container, .cdk-dialog-container, mat-drawer-container"
        )
        if dialog.count() > 0 and dialog.first.is_visible():
            return
        assert "/new" in self.page.url or "/create" in self.page.url, (
            f"Criacao nao abriu modal nem navegou para tela de novo registro. URL: {self.page.url}"
        )

    def close_create_modal(self) -> None:
        if "/new" in self.page.url:
            self.page.go_back()
            self.page.wait_for_load_state("networkidle")
        else:
            self.close_modal()

    def click_row_menu(self, row_index: int = 0) -> None:
        self.page.locator("mat-icon:has-text('more_vert')").nth(row_index).click()
        self.page.wait_for_timeout(500)

    def click_first_row(self) -> None:
        self.page.locator("mat-row, tr.mat-row, mat-list-item").first.click()
        self.page.wait_for_load_state("networkidle")


# ─────────────────────────────────────────────────────────────

class RegistrationsOperationsPage(BaseRegistrationPage):
    URL = routes.REGISTRATION_OPERATIONS
    TITLE_TEXT = "Operações"

    def assert_detail_page_loaded(self) -> None:
        """Clicar numa operacao abre o formulario de edicao (.../operations/edit/<id>)."""
        expect(self.page).to_have_url(re.compile(r"/edit/\d+"), timeout=10000)
        expect(self.page.locator("mat-form-field:has-text('Nome da Operação')").first).to_be_visible()


class RegistrationsEstablishmentsPage(BaseRegistrationPage):
    URL = routes.REGISTRATION_ESTABLISHMENTS
    TITLE_TEXT = "Estabelecimentos"

    # Colunas específicas
    COL_LOCAL = "text=Local"
    COL_CARREGADORES = "text=Carregadores"
    COL_RESPONSAVEL = "text=Responsável"
    COL_OPERACAO = "text=Operação"
    COL_STATUS = "text=Status"

    def assert_table_columns_visible(self) -> None:
        for col in [self.COL_LOCAL, self.COL_CARREGADORES, self.COL_RESPONSAVEL, self.COL_OPERACAO, self.COL_STATUS]:
            expect(self.page.locator(col).first).to_be_visible()

    def assert_detail_page_loaded(self) -> None:
        """Clicar num estabelecimento abre o formulario de edicao (.../establishments/edit/<id>)."""
        expect(self.page).to_have_url(re.compile(r"/edit/\d+"), timeout=10000)
        expect(self.page.locator("mat-form-field:has-text('Nome do Estabelecimento')").first).to_be_visible()


class RegistrationsChargersPage(BaseRegistrationPage):
    URL = routes.REGISTRATION_CHARGERS
    TITLE_TEXT = "Carregadores"

    def assert_detail_page_loaded(self) -> None:
        """Clicar num carregador aqui abre o formulario de edicao do cadastro
        (URL .../chargers/edit/<id>), diferente do detalhe operacional do
        Painel de Controle (que tem GET CONFIG/SET CONFIG)."""
        expect(self.page).to_have_url(re.compile(r"/edit/\d+"), timeout=10000)
        expect(self.page.locator("mat-form-field:has-text('Tipo do Carregador')").first).to_be_visible()


class RegistrationsVehiclesPage(BaseRegistrationPage):
    URL = routes.REGISTRATION_VEHICLES
    TITLE_TEXT = "Veículos"

    COL_VERSAO = "text=Versão"
    COL_FABRICANTE = "text=Fabricante"
    COL_CAPACIDADE = "text=Capacidade da Bateria"
    COL_AUTONOMIA = "text=Autonomia"

    def assert_table_columns_visible(self) -> None:
        for col in [self.COL_VERSAO, self.COL_FABRICANTE, self.COL_CAPACIDADE, self.COL_AUTONOMIA]:
            expect(self.page.locator(col).first).to_be_visible()

    def assert_detail_page_loaded(self) -> None:
        """Clicar num veiculo abre o formulario de edicao (.../vehicles/edit/<id>)."""
        expect(self.page).to_have_url(re.compile(r"/edit/\d+"), timeout=10000)
        expect(self.page.locator("mat-form-field:has-text('Fabricante')").first).to_be_visible()


class RegistrationsUsersPage(BaseRegistrationPage):
    URL = routes.REGISTRATION_USERS
    TITLE_TEXT = "Usuários"


class RegistrationsVouchersPage(BaseRegistrationPage):
    URL = routes.REGISTRATION_VOUCHERS
    TITLE_TEXT = "Vouchers"


class RegistrationsTariffsPage(BaseRegistrationPage):
    URL = routes.REGISTRATION_TARIFFS
    TITLE_TEXT = "Tarifas da Recarga"


class RegistrationsIdleFeesPage(BaseRegistrationPage):
    URL = routes.REGISTRATION_IDLE_FEES
    TITLE_TEXT = "Taxas de ociosidade"


# ─────────────────────────────────────────────────────────────
# Telas novas, ainda so em QA (ver tests/test_11_qa_only_screens.py).

class RegistrationsDistributorsPage(BaseRegistrationPage):
    URL = routes.DISTRIBUTORS
    TITLE_TEXT = "Distribuidoras"

    COL_RAZAO_SOCIAL = "text=Razão Social"
    COL_NOME_FANTASIA = "text=Nome Fantasia"
    COL_CNPJ = "text=CNPJ"
    COL_ESTADO = "text=Estado"
    COL_STATUS = "text=Status"

    def assert_table_columns_visible(self) -> None:
        for col in [self.COL_RAZAO_SOCIAL, self.COL_NOME_FANTASIA, self.COL_CNPJ, self.COL_ESTADO, self.COL_STATUS]:
            expect(self.page.locator(col).first).to_be_visible()

    def assert_detail_page_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/edit/\d+"), timeout=10000)
        expect(self.page.locator("mat-form-field:has-text('Razão social')").first).to_be_visible()


class RegistrationsEnergyTariffsPage(BaseRegistrationPage):
    URL = routes.ENERGY_TARIFFS
    TITLE_TEXT = "Tarifas de Energia"

    COL_MES_REFERENCIA = "text=Mês de Referência"
    COL_DISTRIBUIDORA = "text=Distribuidora"
    COL_PROXIMO_REAJUSTE = "text=Próximo Reajuste"

    def assert_table_columns_visible(self) -> None:
        for col in [self.COL_MES_REFERENCIA, self.COL_DISTRIBUIDORA, self.COL_PROXIMO_REAJUSTE]:
            expect(self.page.locator(col).first).to_be_visible()

    def assert_detail_page_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/edit/\d+"), timeout=10000)
        expect(self.page.locator("mat-form-field:has-text('Distribuidora')").first).to_be_visible()


class RegistrationsFlagsPage(BaseRegistrationPage):
    URL = routes.FLAGS
    TITLE_TEXT = "Bandeiras"

    COL_MES_REFERENCIA = "text=Mês de Referência"
    COL_BANDEIRA = "text=Bandeira"
    COL_VALOR = "text=Valor"
    COL_DATA_REAJUSTE = "text=Data de Reajuste"

    def assert_table_columns_visible(self) -> None:
        for col in [self.COL_MES_REFERENCIA, self.COL_BANDEIRA, self.COL_VALOR, self.COL_DATA_REAJUSTE]:
            expect(self.page.locator(col).first).to_be_visible()

    def assert_detail_page_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/edit/\d+"), timeout=10000)
        expect(self.page.locator("mat-form-field:has-text('Data de Reajuste')").first).to_be_visible()
