"""
Regressao confiavel do portal.

Cobre navegacao, menus de acoes, downloads e fluxos criticos de negocio.
"""

import pytest
from playwright.sync_api import Page, expect

from pages import routes
from tests.support import regression_cases as cases
from tests.support.role_profiles import (
    current_profile,
    profile_route_ids,
    profile_row_menu_ids,
    skip_if_disabled,
)
from tests.support.portal_regression import (
    DESTRUCTIVE_ACTIONS,
    apply_recharges_filter,
    assert_menu_download_or_feedback,
    assert_safe_option_feedback,
    click_first_charger_row,
    close_overlays,
    filter_by_date,
    get_first_row_date,
    open_first_row_menu,
    open_portal_route,
    open_three_dot_menu,
    safe_menu_options,
    select_first_checkbox,
)


PROFILE = current_profile()


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize("route, route_name", PROFILE.routes, ids=profile_route_ids(PROFILE))
def test_portal_routes_load_without_broken_shell(page: Page, route: str, route_name: str):
    """Todas as rotas criticas devem abrir autenticadas e com conteudo util."""
    open_portal_route(page, route)


@pytest.mark.regression
@pytest.mark.menu
@pytest.mark.parametrize("route, route_name", PROFILE.routes, ids=profile_route_ids(PROFILE))
def test_three_dot_menu_opens_and_lists_options(page: Page, route: str, route_name: str):
    """Menus de tres pontos devem abrir e exibir opcoes reais."""
    portal = open_portal_route(page, route)
    open_three_dot_menu(page)

    labels = portal.get_visible_menu_items()
    assert labels, f"Menu de tres pontos sem opcoes em {route_name}"

    if route != routes.REGISTRATION_CHARGERS:
        # Carregadores e excecao confirmada: o menu por linha pode conter so
        # Soft/Hard Reset (acao operacional do proprio carregador) sem outra
        # opcao segura, e isso e esperado, nao falta de acao no menu.
        assert not all(DESTRUCTIVE_ACTIONS.search(label) for label in labels), (
            f"Menu de {route_name} contem apenas acoes destrutivas: {labels}"
        )

    close_overlays(page)


@pytest.mark.regression
@pytest.mark.menu
@pytest.mark.parametrize("route, route_name", PROFILE.routes, ids=profile_route_ids(PROFILE))
def test_safe_three_dot_actions_open_feedback(page: Page, route: str, route_name: str):
    """Acoes seguras do menu devem abrir modal, toast ou gerar arquivo."""
    if route == routes.INVOICES_ESTABLISHMENTS:
        pytest.skip("Baixar fatura de estabelecimento exige selecionar uma linha antes.")

    portal = open_portal_route(page, route)
    open_three_dot_menu(page)

    labels = portal.get_visible_menu_items()
    safe_labels = safe_menu_options(labels)
    if not safe_labels:
        pytest.skip(f"Nenhuma acao segura conhecida no menu de {route_name}: {labels}")

    assert_safe_option_feedback(page, portal, safe_labels[0], route_name)


@pytest.mark.regression
def test_control_panel_charger_row_opens_detail(page: Page):
    """Painel de Controle: clicar em um carregador deve abrir seus detalhes."""
    skip_if_disabled(
        PROFILE.validate_control_panel_charger,
        f"{PROFILE.name} nao valida detalhe de carregador no Painel de Controle.",
    )
    open_portal_route(page, routes.CONTROL_PANEL)
    click_first_charger_row(page)

    assert routes.CONTROL_PANEL in page.url
    expect(page.get_by_text("GET CONFIG")).to_be_visible(timeout=10000)
    expect(page.get_by_text("SET CONFIG")).to_be_visible()
    expect(page.get_by_text("SERIAL")).to_be_visible()
    expect(page.get_by_text("FIRMWARE")).to_be_visible()


@pytest.mark.regression
@pytest.mark.reports
@pytest.mark.download
@pytest.mark.parametrize(
    "menu_label",
    cases.RECHARGE_MENU_ACTIONS,
    ids=cases.RECHARGE_MENU_ACTIONS,
)
def test_recharges_selected_recharge_menu_actions(page: Page, menu_label: str):
    """Recargas: selecionar uma recarga e validar relatorio/fatura/CSV."""
    skip_if_disabled(
        PROFILE.validate_recharge_actions,
        f"{PROFILE.name} nao valida acoes de Recargas.",
    )
    portal = open_portal_route(page, routes.REPORT_RECHARGES)
    select_first_checkbox(page, "Relatorios - Recargas")
    assert_menu_download_or_feedback(page, portal, menu_label, "Relatorios - Recargas")


@pytest.mark.regression
@pytest.mark.reports
@pytest.mark.download
def test_recharges_repasse_report_after_filter(page: Page):
    """Recargas: filtrar por mes + operacao + estabelecimento libera o Repasse.

    Sem esse filtro a opcao Repasse fica desabilitada no menu.
    """
    skip_if_disabled(
        PROFILE.validate_repasse_report,
        f"{PROFILE.name} nao valida o relatorio de Repasse.",
    )
    portal = open_portal_route(page, routes.REPORT_RECHARGES)
    apply_recharges_filter(page, PROFILE.repasse_operation, PROFILE.repasse_establishment)
    assert_menu_download_or_feedback(page, portal, "Repasse", "Relatorios - Recargas")


@pytest.mark.regression
@pytest.mark.reports
@pytest.mark.download
def test_wallets_export_csv_from_three_dot_menu(page: Page):
    """Carteiras: filtra pela data da carteira mais recente e exporta CSV so dela.

    Exportar sem filtro estoura o limite de linhas do portal (~2000 carteiras)
    e retorna erro em vez de arquivo, entao o filtro por data e obrigatorio aqui.
    """
    skip_if_disabled(
        PROFILE.validate_wallet_export,
        f"{PROFILE.name} nao valida exportacao de Carteiras.",
    )
    portal = open_portal_route(page, routes.REPORT_WALLETS)
    latest_date = get_first_row_date(page, "Relatorios - Carteiras")
    filter_by_date(page, latest_date)
    assert_menu_download_or_feedback(page, portal, "Exportar CSV", "Relatorios - Carteiras")


@pytest.mark.regression
@pytest.mark.download
def test_invoices_operations_selected_operation_download_invoice(page: Page):
    """Faturas > Operacoes: selecionar operacao e baixar fatura."""
    skip_if_disabled(
        PROFILE.validate_invoice_operation,
        f"{PROFILE.name} nao valida fatura de Operacoes.",
    )
    portal = open_portal_route(page, routes.INVOICES_OPERATIONS)
    select_first_checkbox(page, "Faturas - Operacoes")
    assert_menu_download_or_feedback(page, portal, "Baixar Fatura", "Faturas - Operacoes")


@pytest.mark.regression
@pytest.mark.download
def test_invoices_establishments_selected_establishment_download_invoice(page: Page):
    """Faturas > Estabelecimentos: selecionar estabelecimento e baixar fatura."""
    skip_if_disabled(
        PROFILE.validate_invoice_establishment,
        f"{PROFILE.name} nao valida fatura de Estabelecimentos.",
    )
    portal = open_portal_route(page, routes.INVOICES_ESTABLISHMENTS)
    select_first_checkbox(page, "Faturas - Estabelecimentos")
    assert_menu_download_or_feedback(page, portal, "Baixar Fatura", "Faturas - Estabelecimentos")


@pytest.mark.regression
@pytest.mark.menu
@pytest.mark.parametrize(
    "route, route_name",
    PROFILE.row_menu_cases,
    ids=profile_row_menu_ids(PROFILE),
)
def test_first_row_three_dot_menu_opens(page: Page, route: str, route_name: str):
    """Menus por linha devem abrir sem acionar operacoes destrutivas."""
    portal = open_portal_route(page, route)
    open_first_row_menu(page, route_name)

    labels = portal.get_visible_menu_items()
    assert labels, f"Menu de linha sem opcoes em {route_name}"
    close_overlays(page)
