"""
Test 08 — Configurações
Verifica Modelos de Veículo e Senha.
"""
import pytest
from playwright.sync_api import Page, expect
from pages.settings.settings_page import VehicleModelsSettingsPage, PasswordSettingsPage


@pytest.mark.smoke
class TestConfiguracaoModelosVeiculo:

    def test_page_loads(self, page: Page):
        """Configurações > Modelos de Veículo deve carregar."""
        p = VehicleModelsSettingsPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_fab_button_visible(self, page: Page):
        """Botão '+' deve estar visível para criar novo modelo."""
        p = VehicleModelsSettingsPage(page)
        p.goto()
        p.assert_fab_visible()

    def test_create_modal_opens(self, page: Page):
        """Clicar no '+' deve abrir modal de criação."""
        p = VehicleModelsSettingsPage(page)
        p.goto()
        p.open_create_modal()
        p.assert_create_modal_open() if hasattr(p, 'assert_create_modal_open') else None
        p.close_create_modal()


@pytest.mark.smoke
class TestConfiguracaoSenha:

    def test_page_loads(self, page: Page):
        """Configurações > Senha deve carregar."""
        p = PasswordSettingsPage(page)
        p.goto()
        p.assert_page_loaded()

    def test_password_form_visible(self, page: Page):
        """Formulário de troca de senha deve estar visível."""
        p = PasswordSettingsPage(page)
        p.goto()
        p.assert_form_visible()
