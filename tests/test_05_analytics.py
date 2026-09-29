"""
Test 05 — Analytics
Verifica Estratégico, Manutenção, Operacional: dashboards nativos que
substituíram os antigos embeds do Power BI. Para cada aba superior de cada
tela, valida que nenhuma chamada a API do backend retornou erro.
"""
import pytest
from playwright.sync_api import Page

from pages.analytics.strategic_page import StrategicAnalyticsPage
from pages.analytics.maintenance_page import MaintenanceAnalyticsPage
from pages.analytics.operational_page import OperationalAnalyticsPage
from tests.support.portal_regression import assert_backend_responses_ok, capture_backend_responses


@pytest.mark.smoke
@pytest.mark.regression
class TestAnalyticsEstrategico:

    def test_page_loads(self, page: Page):
        """Analytics Estratégico deve carregar com as abas superiores visíveis."""
        p = StrategicAnalyticsPage(page)
        p.goto()
        p.assert_page_loaded()

    @pytest.mark.parametrize(
        "tab_index, tab_label",
        StrategicAnalyticsPage.TABS,
        ids=[label for _, label in StrategicAnalyticsPage.TABS],
    )
    def test_tab_loads_without_api_errors(self, page: Page, tab_index: int, tab_label: str):
        """Cada aba deve carregar sem que a API do backend retorne erro."""
        p = StrategicAnalyticsPage(page)
        p.goto()
        with capture_backend_responses(page) as responses:
            p.click_tab(tab_index)
            page.wait_for_timeout(1500)
        assert_backend_responses_ok(responses, f"Analytics Estrategico: aba '{tab_label}'")


@pytest.mark.smoke
@pytest.mark.regression
class TestAnalyticsManutencao:

    def test_page_loads(self, page: Page):
        """Analytics Manutenção deve carregar com as abas superiores visíveis."""
        p = MaintenanceAnalyticsPage(page)
        p.goto()
        p.assert_page_loaded()

    @pytest.mark.parametrize(
        "tab_index, tab_label",
        MaintenanceAnalyticsPage.TABS,
        ids=[label for _, label in MaintenanceAnalyticsPage.TABS],
    )
    def test_tab_loads_without_api_errors(self, page: Page, tab_index: int, tab_label: str):
        """Cada aba deve carregar sem que a API do backend retorne erro."""
        p = MaintenanceAnalyticsPage(page)
        p.goto()
        with capture_backend_responses(page) as responses:
            p.click_tab(tab_index)
            page.wait_for_timeout(1500)
        assert_backend_responses_ok(responses, f"Analytics Manutencao: aba '{tab_label}'")


@pytest.mark.smoke
@pytest.mark.regression
class TestAnalyticsOperacional:

    def test_page_loads(self, page: Page):
        """Analytics Operacional deve carregar com as abas superiores visíveis."""
        p = OperationalAnalyticsPage(page)
        p.goto()
        p.assert_page_loaded()

    @pytest.mark.parametrize(
        "tab_index, tab_label",
        OperationalAnalyticsPage.TABS,
        ids=[label for _, label in OperationalAnalyticsPage.TABS],
    )
    def test_tab_loads_without_api_errors(self, page: Page, tab_index: int, tab_label: str):
        """Cada aba deve carregar sem que a API do backend retorne erro."""
        p = OperationalAnalyticsPage(page)
        p.goto()
        with capture_backend_responses(page) as responses:
            p.click_tab(tab_index)
            page.wait_for_timeout(1500)
        assert_backend_responses_ok(responses, f"Analytics Operacional: aba '{tab_label}'")
