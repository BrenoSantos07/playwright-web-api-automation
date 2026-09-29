"""Base Page — métodos comuns a todas as páginas."""
import os
import re
from urllib.parse import urlparse
from playwright.sync_api import Page, expect, TimeoutError as PlaywrightTimeoutError

BASE_URL = os.getenv("BASE_URL", "https://example-qa-portal.example.com")


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = BASE_URL

    # ── Navegação ──────────────────────────────────────────────────────────

    def goto(self, path: str) -> None:
        target = f"{self.base_url}{path}"
        current = self.page.url
        if current != "about:blank" and urlparse(current).path.rstrip("/") == path.rstrip("/"):
            return

        self.page.goto(target)
        self.page.wait_for_load_state("domcontentloaded")
        try:
            self.page.wait_for_load_state("networkidle", timeout=8000)
        except PlaywrightTimeoutError:
            # Portais SPA podem manter polling em background; o teste valida a UI abaixo.
            pass

    # ── Toolbar / Menu ⋮ ──────────────────────────────────────────────────

    def click_filter_button(self) -> None:
        """Clica no botão de filtro (ícone tune/sliders) da toolbar."""
        self.page.locator(
            "mat-icon:has-text('tune'), button[aria-label='tune']"
        ).first.click()
        self.page.wait_for_timeout(500)

    def click_refresh_button(self) -> None:
        """Clica no botão de refresh."""
        self.page.locator(
            "mat-icon:has-text('refresh'), button[aria-label='refresh']"
        ).first.click()
        self.page.wait_for_load_state("networkidle")

    # ── Modal / Dialog ────────────────────────────────────────────────────

    def close_modal(self) -> None:
        """Fecha modal clicando em Cancelar ou pressionando ESC."""
        cancel = self.page.locator(
            "button:has-text('CANCELAR'), button:has-text('Cancelar')"
        )
        if cancel.count() > 0 and cancel.first.is_visible():
            cancel.first.click()
        else:
            self.page.keyboard.press("Escape")
        self.page.wait_for_timeout(500)

    # ── Assertions de página ──────────────────────────────────────────────

    def assert_page_loaded(self, title_text: str = None) -> None:
        """Verifica que a página carregou sem erro crítico."""
        expect(self.page.locator("body")).to_be_visible()
        if title_text:
            expect(self.page.get_by_text(title_text).first).to_be_visible()
        self.assert_no_critical_error_visible()

    def assert_authenticated_route(self) -> None:
        """Falha se a rota protegida voltou para login."""
        assert "/login" not in self.page.url.lower(), (
            f"Sessao caiu para login. URL atual: {self.page.url}"
        )

    def assert_no_critical_error_visible(self) -> None:
        """Detecta telas de erro genericas que ainda renderizam body."""
        body = (self.page.locator("body").inner_text(timeout=5000) or "").lower()
        critical_terms = [
            "application error",
            "chunkloaderror",
            "erro inesperado",
            "erro interno",
            "erro 500",
            "500 internal",
            "internal server error",
            "404 not found",
            "failed to fetch",
            "not found",
        ]
        hits = [term for term in critical_terms if term in body]
        assert not hits, (
            f"Pagina aparenta erro critico ({', '.join(hits)}). URL: {self.page.url}"
        )

    def assert_any_main_content_visible(self) -> None:
        """Garante que a tela tem conteudo util, nao apenas shell vazio."""
        content = self.page.locator(
            "mat-card, mat-table, table, mat-list, mat-tab-group, canvas, svg, "
            "form, app-root > *:not(router-outlet), [role='table'], [role='list'], "
            "[class*='chart'], [class*='card'], [class*='dashboard'], [class*='kpi']"
        ).first
        if content.count() > 0 and content.is_visible(timeout=5000):
            return

        body_text = (self.page.locator("body").inner_text(timeout=5000) or "").strip()
        assert len(body_text) > 20, f"Pagina sem conteudo util. URL: {self.page.url}"

    def get_visible_menu_items(self) -> list[str]:
        """Retorna textos das opcoes de menu abertas."""
        menu_items = self.page.locator("[role='menuitem'], .mat-menu-item, button.mat-menu-item")
        return [
            text
            for i in range(menu_items.count())
            if menu_items.nth(i).is_visible()
            and (text := (menu_items.nth(i).inner_text() or "").strip())
        ]

    def assert_table_has_rows(self, min_rows: int = 1) -> None:
        """Verifica que a tabela tem pelo menos min_rows linhas."""
        rows = self.page.locator(
            "mat-list-item, tr.mat-row, mat-row, .list-item"
        ).count()
        assert rows >= min_rows, f"Esperado >= {min_rows} linhas, encontrado {rows}"

    def get_row_count(self) -> int:
        """Retorna o número de linhas visíveis na tabela/lista."""
        return self.page.locator("mat-row, tr.mat-row, mat-list-item").count()

    def assert_fab_button_visible(self) -> None:
        """Verifica que o botão FAB '+' está visível."""
        fab = self.page.locator(
            "button.mat-fab, button[aria-label='add'], "
            "mat-icon:has-text('add')"
        ).first
        expect(fab).to_be_visible()

    def assert_toolbar_visible(self) -> None:
        """Verifica que a toolbar está visível (usa o ícone de modo noturno, presente em toda tela)."""
        expect(self.page.locator("mat-icon:has-text('dark_mode')").first).to_be_visible()

    # ── Row Menu (⋮ por linha) ────────────────────────────────────────────

    def click_row_menu(self, row_index: int = 0) -> None:
        """Clica no botão ⋮ de uma linha específica da tabela."""
        self.page.locator("mat-icon:has-text('more_vert')").nth(row_index).click()
        self.page.wait_for_timeout(500)

    # ── Screenshot ────────────────────────────────────────────────────────

    def take_screenshot(self, name: str) -> None:
        os.makedirs("reports/screenshots", exist_ok=True)
        self.page.screenshot(path=f"reports/screenshots/{name}.png")

    # ── FAB (+) ───────────────────────────────────────────────────────────

    def click_fab_add(self) -> None:
        """Clica no botão flutuante '+' para criar novo item."""
        self.page.locator(
            "button.mat-fab, .fab-button, button[aria-label='add']"
        ).first.click()
        self.page.wait_for_timeout(1000)

    # ── Voltar ────────────────────────────────────────────────────────────

    def click_back(self) -> None:
        """Clica no botão de voltar (←)."""
        self.page.locator(
            "button[aria-label='arrow_back'], mat-icon:has-text('arrow_back')"
        ).first.click()
        self.page.wait_for_load_state("networkidle")
