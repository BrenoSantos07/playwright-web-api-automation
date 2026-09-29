"""Helpers compartilhados da regressao confiavel."""

import os
import re
import unicodedata
from contextlib import contextmanager
from datetime import date
from pathlib import Path

import pytest
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, expect

from pages.base_page import BasePage


# Host da API de backend (distinto do host estatico do front-end em BASE_URL).
# Descoberto monitorando a rede real durante um download de fatura:
# GET https://api.example-qa-portal.example.com/api/invoices/operation/<id>/pdf -> 200
API_HOST = os.getenv("API_HOST", "api.example-qa-portal.example.com")
API_HOST_PATTERN = re.compile(re.escape(API_HOST), re.I)

DESTRUCTIVE_ACTIONS = re.compile(
    r"excluir|remover|deletar|delete|inativar|desativar|bloquear|cancelar|reset",
    re.I,
)
SAFE_DIALOG_ACTIONS = re.compile(
    r"filtrar|filtro|data|periodo|visualizar|detalhes|editar|alterar",
    re.I,
)
EXPORT_ACTIONS = re.compile(r"exportar|download|pdf|relatorio|fatura", re.I)
ERROR_FEEDBACK_TERMS = re.compile(
    r"n.o foi poss.vel|n.o foi encontrado|erro ao|falha ao|tente novamente",
    re.I,
)
DATE_VALUE_REGEX = re.compile(r"\d{2}/\d{2}/\d{4}")
MONTHS_PT = {
    1: "janeiro", 2: "fevereiro", 3: "março", 4: "abril", 5: "maio", 6: "junho",
    7: "julho", 8: "agosto", 9: "setembro", 10: "outubro", 11: "novembro", 12: "dezembro",
}

# Alguns menus concatenam nome do icone e texto da opcao.
MENU_ICON_PREFIXES = re.compile(
    r"^(tune|date_range|calendar_today|event|file_download|download|save_alt|"
    r"picture_as_pdf|visibility|edit|search|filter_list)",
    re.I,
)

TOP_MENU_BUTTON_SELECTOR = (
    "button.mat-menu-trigger:has(mat-icon:has-text('more_vert')), "
    "button[aria-haspopup='menu']:has(mat-icon:has-text('more_vert')), "
    "button[aria-label='more_vert'][aria-haspopup='menu'], "
    "button[aria-label*='mais' i][aria-haspopup='menu']"
)

MENU_PANEL_SELECTOR = ".cdk-overlay-pane [role='menu'], .cdk-overlay-pane .mat-menu-panel"
MENU_ITEM_SELECTOR = ".cdk-overlay-pane [role='menuitem'], .cdk-overlay-pane button.mat-menu-item"
ROW_SELECTOR = "mat-row, tr.mat-row, mat-list-item"
ROW_CHECKBOX_SELECTORS = [
    "mat-row",
    "tr.mat-row",
    "tbody tr",
    ".mat-row:not(.mat-header-row)",
]
CHECKED_ROW_SELECTOR = (
    "mat-row mat-checkbox.mat-checkbox-checked, "
    "tr.mat-row mat-checkbox.mat-checkbox-checked, "
    "tbody tr mat-checkbox.mat-checkbox-checked"
)


def open_portal_route(page: Page, route: str) -> BasePage:
    """Abre uma rota autenticada e valida saude basica da tela."""
    portal = BasePage(page)
    portal.goto(route)
    portal.assert_authenticated_route()
    assert route in page.url, f"Rota {route} redirecionou para {page.url}"
    portal.assert_page_loaded()
    portal.assert_any_main_content_visible()
    return portal


def open_three_dot_menu(page: Page, index: int = 0) -> None:
    """Abre um menu superior de tres pontos."""
    buttons = page.locator(TOP_MENU_BUTTON_SELECTOR)
    visible_buttons = [i for i in range(buttons.count()) if buttons.nth(i).is_visible()]
    if not visible_buttons or index >= len(visible_buttons):
        pytest.skip("Tela nao possui menu de tres pontos visivel.")

    buttons.nth(visible_buttons[index]).click()
    expect(_open_menu(page)).to_be_visible(timeout=5000)


def open_first_row_menu(page: Page, route_name: str) -> None:
    """Abre o menu de tres pontos da primeira linha da lista/tabela."""
    rows = page.locator(ROW_SELECTOR)
    if rows.count() == 0:
        pytest.skip(f"{route_name} nao possui linhas para validar menu.")

    row_menu = rows.first.locator(
        "button:has(mat-icon:has-text('more_vert')), "
        "button[aria-label='more_vert'], mat-icon:has-text('more_vert')"
    ).first
    if row_menu.count() == 0:
        pytest.skip(f"{route_name} nao possui menu de linha visivel.")

    row_menu.click()
    expect(_open_menu(page)).to_be_visible(timeout=5000)


def select_first_checkbox(page: Page, route_name: str) -> None:
    """Seleciona somente um checkbox de linha, nunca o checkbox do cabecalho."""
    for row_selector in ROW_CHECKBOX_SELECTORS:
        rows = page.locator(row_selector)
        for row_index in range(rows.count()):
            row = rows.nth(row_index)
            if not row.is_visible():
                continue

            checkbox = row.locator("mat-checkbox").first
            if checkbox.count() == 0 or not checkbox.is_visible():
                continue

            checkbox.click()
            page.wait_for_timeout(500)
            assert_only_one_row_checkbox_selected(page, route_name)
            return

    pytest.skip(f"{route_name} nao possui checkbox de linha visivel para selecionar.")


def assert_only_one_row_checkbox_selected(page: Page, route_name: str) -> None:
    """Valida que apenas uma linha visivel ficou selecionada."""
    checked_rows = page.locator(CHECKED_ROW_SELECTOR)
    checked_count = sum(
        1 for i in range(checked_rows.count()) if checked_rows.nth(i).is_visible()
    )
    assert checked_count == 1, (
        f"{route_name}: esperado selecionar 1 linha, mas foram selecionadas {checked_count}."
    )


def get_first_row_date(page: Page, route_name: str) -> str:
    """Le a data (DD/MM/AAAA) da primeira linha visivel, a mais recente da lista."""
    rows = page.locator(ROW_SELECTOR)
    if rows.count() == 0:
        pytest.skip(f"{route_name} nao possui linhas para ler data.")

    row_text = rows.first.inner_text() or ""
    match = DATE_VALUE_REGEX.search(row_text)
    assert match, f"{route_name}: nao encontrei data na primeira linha: {row_text!r}"
    return match.group(0)


def filter_by_date(page: Page, date_value: str) -> None:
    """Abre o filtro pelo menu de tres pontos e filtra a tabela por uma data especifica (DD/MM/AAAA).

    O campo Data e readonly: a selecao e feita pelo calendario do datepicker,
    nao por digitacao direta no input.
    """
    open_three_dot_menu(page)
    page.get_by_role("menuitem", name=re.compile("filtrar", re.I)).first.click()
    expect(page.locator("mat-dialog-container, .cdk-dialog-container").first).to_be_visible(timeout=5000)

    day, month, year = (int(part) for part in date_value.split("/"))
    pick_calendar_date(page, 0, date(year, month, day))

    page.get_by_role("button", name=re.compile(r"^filtrar$", re.I)).last.click()
    page.wait_for_load_state("networkidle")


def pick_calendar_date(page: Page, toggle_index: int, date_value: date) -> None:
    """Abre o datepicker (pelo indice do icone de calendario) e clica no dia certo.

    Os campos de data desses modais sao readonly: so da pra preencher clicando
    no calendario. O calendario abre no mes atual; se date_value for de outro
    mes, navega para tras (Previous month) ate a data aparecer.
    """
    toggles = page.locator("mat-datepicker-toggle button, button[aria-label='Open calendar']")
    toggles.nth(toggle_index).click()
    page.wait_for_timeout(300)

    expect(page.locator("mat-calendar, .mat-calendar").first).to_be_visible(timeout=5000)

    aria_label = f"{date_value.day} de {MONTHS_PT[date_value.month]} de {date_value.year}"
    cell = page.locator(f".mat-calendar-body-cell[aria-label='{aria_label}']")
    prev_month_button = page.locator("button[aria-label='Previous month']").first
    for _ in range(12):
        if cell.count() > 0:
            break
        prev_month_button.click()
        page.wait_for_timeout(300)

    cell.first.click()
    page.wait_for_timeout(300)


def select_mat_option(page: Page, dialog, field_label: str, option_text: str) -> None:
    """Abre um mat-select dentro de um dialog e seleciona a opcao pelo texto."""
    select = dialog.locator(f"mat-form-field:has-text('{field_label}') mat-select").first
    select.click(timeout=15000)
    page.wait_for_timeout(300)

    option = page.locator(".cdk-overlay-pane mat-option").filter(
        has_text=re.compile(re.escape(option_text), re.I)
    )
    assert option.count() > 0, f"Opcao '{option_text}' nao encontrada no campo {field_label}."
    option.first.click()
    page.wait_for_timeout(500)


def apply_recharges_filter(page: Page, operation_name: str, establishment_name: str) -> None:
    """Filtra Recargas pelo mes atual + Operacao + Estabelecimento.

    Esse filtro e o que libera a opcao Repasse no menu, que fica desabilitada
    por padrao (sem ele, o menu so mostra Filtrar/Exportar CSV habilitados).
    """
    open_three_dot_menu(page)
    page.get_by_role("menuitem", name=re.compile("filtrar", re.I)).first.click()
    dialog = page.locator("mat-dialog-container, .cdk-dialog-container").first
    expect(dialog).to_be_visible(timeout=5000)

    today = date.today()
    pick_calendar_date(page, 0, today.replace(day=1))
    pick_calendar_date(page, 1, today)

    select_mat_option(page, dialog, "Operação", operation_name)
    select_mat_option(page, dialog, "Estabelecimento", establishment_name)

    dialog.get_by_role("button", name=re.compile("selecionar", re.I)).click()
    page.wait_for_load_state("networkidle")


def click_first_charger_row(page: Page) -> None:
    """Clica no primeiro carregador visivel no Painel de Controle."""
    rows = page.locator("mat-row.clickable-row")
    if rows.count() == 0:
        pytest.skip("Painel de Controle nao possui carregadores visiveis.")

    rows.first.click()
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(1500)


def close_overlays(page: Page) -> None:
    """Fecha menus/modais simples usando ESC."""
    page.keyboard.press("Escape")
    page.wait_for_timeout(300)


def safe_menu_options(labels: list[str]) -> list[str]:
    """Filtra opcoes de menu que podem ser clicadas sem alterar dados."""
    return [
        label for label in labels
        if not DESTRUCTIVE_ACTIONS.search(label)
        and (SAFE_DIALOG_ACTIONS.search(label) or EXPORT_ACTIONS.search(label))
    ]


@contextmanager
def capture_backend_responses(page: Page):
    """Registra as respostas da API de backend (API_HOST) disparadas durante o bloco."""
    responses: list = []

    def _on_response(response) -> None:
        if API_HOST_PATTERN.search(response.url):
            responses.append(response)

    page.on("response", _on_response)
    try:
        yield responses
    finally:
        page.remove_listener("response", _on_response)


def assert_backend_responses_ok(responses, context_label: str) -> None:
    """Falha se alguma chamada a API do backend nao retornou 200."""
    bad = [f"{r.status} {r.request.method} {r.url}" for r in responses if r.status != 200]
    assert not bad, (
        f"{context_label}: chamada(s) de API com status diferente de 200:\n" + "\n".join(bad)
    )


def assert_export_result(page: Page, portal: BasePage, menu_label: str, route_name: str) -> None:
    """Valida exportacao por download, modal ou toast, e o status da API por tras da acao."""
    Path("reports/downloads").mkdir(parents=True, exist_ok=True)
    option = menu_option_by_label(page, menu_label)
    context_label = f"{route_name}: '{menu_label}'"

    with capture_backend_responses(page) as responses:
        try:
            with page.expect_download(timeout=15000) as download_info:
                option.click()
            download = download_info.value
            filename = download.suggested_filename or f"{safe_file_name(route_name)}.download"
            target = Path("reports/downloads") / filename
            download.save_as(str(target))
            assert_backend_responses_ok(responses, context_label)
            assert target.exists() and target.stat().st_size > 0, (
                f"Exportacao gerou arquivo vazio: {target}"
            )
            return
        except PlaywrightTimeoutError:
            # Alguns fluxos mostram modal/toast em vez de download direto.
            feedback = page.locator(
                "mat-dialog-container, .cdk-dialog-container, "
                "mat-snack-bar-container, [class*='toast'], [class*='snack']"
            ).first
            expect(feedback).to_be_visible(timeout=8000)
            feedback_text = feedback.inner_text() or ""
            assert_backend_responses_ok(responses, context_label)
            assert not ERROR_FEEDBACK_TERMS.search(feedback_text), (
                f"{route_name}: exportar '{menu_label}' retornou erro em vez de gerar arquivo: "
                f"{feedback_text.strip()!r}"
            )
        finally:
            portal.take_screenshot(
                f"regression_{safe_file_name(route_name)}_{safe_file_name(menu_label)}"
            )
            close_overlays(page)


def assert_menu_download_or_feedback(
    page: Page,
    portal: BasePage,
    menu_label: str,
    route_name: str,
) -> None:
    """Abre o menu superior e valida uma acao de download/relatorio/fatura."""
    open_three_dot_menu(page)
    assert_export_result(page, portal, menu_label, route_name)


def assert_safe_option_feedback(page: Page, portal: BasePage, label: str, route_name: str) -> None:
    """Clica em uma opcao segura e valida retorno visual e status da API."""
    if EXPORT_ACTIONS.search(label):
        assert_export_result(page, portal, label, route_name)
        return

    with capture_backend_responses(page) as responses:
        menu_option_by_label(page, label).click()
        feedback = page.locator(
            "mat-dialog-container, .cdk-dialog-container, mat-sidenav, "
            "[role='dialog'], form"
        ).first
        expect(feedback).to_be_visible(timeout=8000)
        assert_backend_responses_ok(responses, f"{route_name}: '{label}'")
    portal.take_screenshot(f"regression_{safe_file_name(route_name)}_{safe_file_name(label)}")
    close_overlays(page)


def menu_option_by_label(page: Page, label: str):
    """Localiza uma opcao do menu aberto pelo texto."""
    expected = normalize_text(clean_menu_label(label))
    items = page.locator(MENU_ITEM_SELECTOR)

    for i in range(items.count()):
        item = items.nth(i)
        if item.is_visible() and expected in normalize_text(item.inner_text() or ""):
            return item

    return items.filter(has_text=re.compile(re.escape(label), re.I)).first


def clean_menu_label(label: str) -> str:
    """Remove prefixos de icone que aparecem junto do texto."""
    cleaned = MENU_ICON_PREFIXES.sub("", label).strip()
    return cleaned or label


def safe_file_name(name: str) -> str:
    """Transforma um texto em nome simples para arquivo."""
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", name).strip("_").lower()


def normalize_text(text: str) -> str:
    """Normaliza texto para comparacoes simples em menus."""
    without_accents = unicodedata.normalize("NFKD", text)
    ascii_text = without_accents.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"\s+", " ", ascii_text).strip().lower()


def _open_menu(page: Page):
    return page.locator(MENU_PANEL_SELECTOR).first
