"""Control Panel — Carregadores (lista e detalhe)."""
from playwright.sync_api import expect
from pages.base_page import BasePage
from pages import routes


class ControlPanelChargersPage(BasePage):
    URL = routes.CONTROL_PANEL

    TITLE = "text=Todos os carregadores"
    CHARGER_LIST_ITEM = "mat-row.clickable-row"

    # Detalhe do carregador
    DETAIL_GET_CONFIG = "button:has-text('GET CONFIG')"
    DETAIL_SET_CONFIG = "button:has-text('SET CONFIG')"
    DETAIL_SOFT_RESET = "button:has-text('SOFT RESET')"
    DETAIL_HARD_RESET = "button:has-text('HARD RESET')"
    DETAIL_LAST_COMM = "text=Última comunicação"
    DETAIL_SERIAL = "text=SERIAL"
    DETAIL_FIRMWARE = "text=FIRMWARE"
    DETAIL_ENERGIA_HOJE = "text=ENERGIA CARREGADA HOJE"
    DETAIL_DISPONIBILIDADE = "text=DISPONIBILIDADE"

    def goto_control_panel(self) -> None:
        self.goto(self.URL)

    def assert_page_loaded(self, title_text: str = None) -> None:
        self.page.wait_for_load_state("networkidle")
        expect(self.page.locator(self.TITLE).first).to_be_visible(timeout=10000)

    def get_charger_count(self) -> int:
        return self.page.locator(self.CHARGER_LIST_ITEM).count()

    def click_first_charger(self) -> None:
        """Clica no primeiro carregador da lista para abrir o detalhe."""
        self.page.locator(self.CHARGER_LIST_ITEM).first.click()
        self.page.wait_for_load_state("networkidle")

    # ── Detalhe do Carregador ──────────────────────────────────

    def assert_detail_page_loaded(self) -> None:
        """Verifica que a página de detalhe do carregador carregou."""
        expect(self.page.locator(self.DETAIL_GET_CONFIG)).to_be_visible(timeout=10000)
        expect(self.page.locator(self.DETAIL_SET_CONFIG)).to_be_visible()
        expect(self.page.locator(self.DETAIL_SOFT_RESET)).to_be_visible()
        expect(self.page.locator(self.DETAIL_HARD_RESET)).to_be_visible()

    def assert_detail_has_info(self) -> None:
        """Verifica campos de informação no detalhe."""
        expect(self.page.locator(self.DETAIL_LAST_COMM).first).to_be_visible()
        expect(self.page.locator(self.DETAIL_SERIAL).first).to_be_visible()
        expect(self.page.locator(self.DETAIL_FIRMWARE).first).to_be_visible()
        expect(self.page.locator(self.DETAIL_ENERGIA_HOJE).first).to_be_visible()
        expect(self.page.locator(self.DETAIL_DISPONIBILIDADE).first).to_be_visible()

    def click_back_to_list(self) -> None:
        self.click_back()
