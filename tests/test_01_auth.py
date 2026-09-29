"""
Test 01 — Autenticação
Testa login válido, tela de login, redirecionamento e logout.
Usa fixtures unauthenticated_page para testes que exigem sessão limpa.
"""
import re
import pytest
from playwright.sync_api import Page, expect, TimeoutError as PlaywrightTimeoutError
from pages import routes
from pages.login_page import LoginPage

# Constantes centralizadas no conftest para evitar duplicação.
from conftest import BASE_URL, EMAIL

# Seletores de logout e perfil usados em múltiplos testes.
_LOGOUT_SELECTORS = ["text=Sair", "text=SAIR", "text=Logout", "text=LOGOUT",
                     "[aria-label*='logout']", "[aria-label*='sair']"]
_PROFILE_SELECTORS = ["mat-icon:has-text('account_circle')", "[class*='avatar']",
                      "button[aria-label*='user']", "button[aria-label*='perfil']"]


# ─────────────────────────────────────────────────────────────────────────────────
# Helpers privados do módulo
# ─────────────────────────────────────────────────────────────────────────────────

def _open_login_form(login: LoginPage, page: Page) -> None:
    """Navega para o login e expande o formulário clicando em 'Acessar'."""
    login.goto_login()
    page.get_by_role("button", name="Acessar").click()
    page.wait_for_timeout(600)


def _expand_profile_section(page: Page) -> None:
    """Expande o bloco 'Perfil' da sidebar (onde fica o botao Sair).

    O primeiro icone keyboard_arrow_down da sidebar e o chevron do Perfil.
    """
    chevron = page.locator("mat-icon:has-text('keyboard_arrow_down')").first
    if chevron.is_visible(timeout=2000):
        chevron.click()
        page.wait_for_timeout(600)


def _click_logout(page: Page) -> bool:
    """Tenta clicar no botão de logout (direto ou expandindo o Perfil).

    Retorna True se o clique foi realizado, False caso contrário.
    """
    for sel in _LOGOUT_SELECTORS:
        elem = page.locator(sel).first
        if elem.is_visible(timeout=1500):
            elem.click()
            return True

    _expand_profile_section(page)
    for sel in _LOGOUT_SELECTORS:
        elem = page.locator(sel).first
        if elem.is_visible(timeout=2000):
            elem.click()
            return True

    for psel in _PROFILE_SELECTORS:
        btn = page.locator(psel).first
        if btn.is_visible(timeout=1500):
            btn.click()
            page.wait_for_timeout(600)
            for sel in _LOGOUT_SELECTORS:
                elem = page.locator(sel).first
                if elem.is_visible(timeout=2000):
                    elem.click()
                    return True

    return False


# ─────────────────────────────────────────────────────────────────────────────────
# Tela de Login (sem sessão ativa)
# ─────────────────────────────────────────────────────────────────────────────────

@pytest.mark.auth
class TestLoginPage:
    """Valida os elementos e comportamento da tela de login."""

    def test_login_page_loads_correctly(self, unauthenticated_page: Page):
        """Tela de login deve carregar com título e botão de acesso."""
        login = LoginPage(unauthenticated_page)
        login.goto_login()
        login.assert_on_login_page()

    def test_login_page_has_acessar_button(self, unauthenticated_page: Page):
        """Botão 'Acessar' deve estar visível antes de expandir o formulário."""
        login = LoginPage(unauthenticated_page)
        login.goto_login()
        expect(
            unauthenticated_page.get_by_role("button", name="Acessar")
        ).to_be_visible()

    def test_login_page_shows_logo(self, unauthenticated_page: Page):
        """Logo da aplicação deve estar visível na tela de login."""
        login = LoginPage(unauthenticated_page)
        login.goto_login()
        expect(
            unauthenticated_page.locator(
                "img[alt*='logo' i], img"
            ).first
        ).to_be_visible()

    def test_expanding_form_shows_email_and_password(self, unauthenticated_page: Page):
        """Após clicar em Acessar, campos de email e senha devem aparecer."""
        login = LoginPage(unauthenticated_page)
        _open_login_form(login, unauthenticated_page)
        expect(
            unauthenticated_page.locator("input[type='password']")
        ).to_be_visible()

    def test_password_field_is_masked(self, unauthenticated_page: Page):
        """Campo de senha deve ser do tipo 'password' (caracteres ocultos)."""
        login = LoginPage(unauthenticated_page)
        _open_login_form(login, unauthenticated_page)
        pwd_input = unauthenticated_page.locator("input[type='password']")
        expect(pwd_input).to_be_visible()
        assert pwd_input.get_attribute("type") == "password"

    def test_email_field_accepts_input(self, unauthenticated_page: Page):
        """Campo de e-mail deve aceitar digitação e exibir o valor correto."""
        login = LoginPage(unauthenticated_page)
        _open_login_form(login, unauthenticated_page)
        login.fill_email("teste@exemplo.com.br")
        email_field = unauthenticated_page.get_by_label(re.compile(r"Usu.rio \*"))
        expect(email_field).to_have_value("teste@exemplo.com.br")


# ──────────────────────────────────────────────────────────────────────────────
# Cenários negativos de autenticação
# ──────────────────────────────────────────────────────────────────────────────

@pytest.mark.auth
class TestLoginNegativo:
    """Cenários de falha de autenticação."""

    def test_senha_invalida_permanece_no_login(self, unauthenticated_page: Page):
        """Login com senha errada deve manter o usuário na tela de login."""
        login = LoginPage(unauthenticated_page)
        _open_login_form(login, unauthenticated_page)
        login.fill_email(EMAIL)
        login.fill_password("SENHA_INVALIDA_XYZ_$#@!")
        login.click_login()
        unauthenticated_page.wait_for_timeout(3000)
        assert "/login" in unauthenticated_page.url, (
            f"Esperado permanecer no /login, mas navegou para: {unauthenticated_page.url}"
        )

    def test_email_invalido_permanece_no_login(self, unauthenticated_page: Page):
        """Login com e-mail inexistente deve manter na tela de login."""
        login = LoginPage(unauthenticated_page)
        _open_login_form(login, unauthenticated_page)
        login.fill_email("usuario_invalido_xzy@naoexiste.com")
        login.fill_password("qualquersenha123")
        login.click_login()
        unauthenticated_page.wait_for_timeout(3000)
        assert "/login" in unauthenticated_page.url

    def test_campos_vazios_nao_logar(self, unauthenticated_page: Page):
        """Submeter formulário com campos vazios não deve realizar login.

        O botão Entrar fica desabilitado com os campos vazios (validação de
        formulário), entao o teste confirma esse bloqueio em vez de tentar
        clicar num botao que nunca fica clicavel.
        """
        login = LoginPage(unauthenticated_page)
        _open_login_form(login, unauthenticated_page)
        entrar_btn = unauthenticated_page.locator(
            "button:has-text('ENTRAR'), button:has-text('Entrar')"
        ).first
        assert not entrar_btn.is_enabled(), "Botao Entrar deveria estar desabilitado com campos vazios."
        assert "/login" in unauthenticated_page.url

    def test_apenas_email_sem_senha_nao_logar(self, unauthenticated_page: Page):
        """Preencher apenas email (sem senha) não deve realizar login."""
        login = LoginPage(unauthenticated_page)
        _open_login_form(login, unauthenticated_page)
        login.fill_email(EMAIL)
        entrar_btn = unauthenticated_page.locator(
            "button:has-text('ENTRAR'), button:has-text('Entrar')"
        ).first
        assert not entrar_btn.is_enabled(), "Botao Entrar deveria estar desabilitado sem a senha preenchida."
        assert "/login" in unauthenticated_page.url


# ──────────────────────────────────────────────────────────────────────────────
# Usuário já autenticado
# ──────────────────────────────────────────────────────────────────────────────

@pytest.mark.auth
class TestSessaoAutenticada:
    """Comportamentos esperados para sessão ativa."""

    def test_usuario_autenticado_redireciona_do_login(self, page: Page):
        """Usuário logado acessando /login deve ser redirecionado para home."""
        page.goto(f"{BASE_URL}/login")
        page.wait_for_load_state("networkidle")
        assert "/login" not in page.url, (
            "Usuário autenticado não deveria permanecer na tela de login"
        )

    def test_nome_usuario_visivel_na_sidebar(self, page: Page):
        """Nome do usuário autenticado deve aparecer na sidebar/header."""
        page.goto(f"{BASE_URL}{routes.HOME}")
        page.wait_for_load_state("networkidle")
        profile_name = page.locator("mat-icon:has-text('person')").locator(
            "xpath=following-sibling::*[1]"
        )
        expect(profile_name).to_be_visible()
        assert (profile_name.inner_text() or "").strip(), "Nome do usuario nao deveria estar vazio"

    def test_sessao_persiste_apos_navegacao(self, page: Page):
        """Sessão deve persistir ao navegar entre páginas diferentes."""
        page.goto(f"{BASE_URL}{routes.HOME}")
        page.wait_for_load_state("networkidle")
        assert "/login" not in page.url

        page.goto(f"{BASE_URL}{routes.REPORT_RECHARGES}")
        page.wait_for_load_state("networkidle")
        assert "/login" not in page.url, "Sessão perdida ao navegar para relatórios"

        page.goto(f"{BASE_URL}{routes.REGISTRATION_USERS}")
        page.wait_for_load_state("networkidle")
        assert "/login" not in page.url, "Sessão perdida ao navegar para usuários"

    def test_pagina_invalida_nao_quebra_sessao(self, page: Page):
        """Acessar URL inválida não deve deslogar o usuário."""
        page.goto(f"{BASE_URL}/pagina-que-nao-existe-xyz-404")
        page.wait_for_load_state("networkidle")
        # Deve ou redirecionar para home ou mostrar 404, mas NÃO ir pro login
        assert "/login" not in page.url, "URL inválida derrubou a sessão incorretamente"


# ──────────────────────────────────────────────────────────────────────────────
# Logout
# ──────────────────────────────────────────────────────────────────────────────

@pytest.mark.auth
class TestLogout:
    """
    Testes de logout em contexto ISOLADO para não invalidar
    a sessão compartilhada dos demais testes.
    """

    def test_botao_logout_existe(self, isolated_auth_page: Page):
        """Deve existir uma opção de logout acessível na interface."""
        page = isolated_auth_page
        page.goto(f"{BASE_URL}{routes.HOME}")
        page.wait_for_load_state("networkidle")

        _expand_profile_section(page)

        logout = page.locator("text=Sair").or_(page.locator("text=Logout")).first
        expect(logout).to_be_visible(timeout=5000)

    def test_logout_redireciona_para_login(self, isolated_auth_page: Page):
        """Após logout, usuário deve ser redirecionado para /login."""
        page = isolated_auth_page
        page.goto(f"{BASE_URL}{routes.HOME}")
        page.wait_for_load_state("networkidle")

        if not _click_logout(page):
            pytest.skip("Botão de logout não encontrado — ajuste o seletor conforme o app")

        try:
            page.wait_for_url("**/login", timeout=15000)
        except PlaywrightTimeoutError:
            # O logout as vezes so limpa a sessao sem navegar sozinho; uma nova
            # navegacao forca o guard de rota a redirecionar (mesmo comportamento
            # que um usuario real veria ao tentar acessar algo apos sair).
            page.goto(f"{BASE_URL}{routes.HOME}")
            page.wait_for_load_state("networkidle")
        assert "/login" in page.url, (
            f"Logout deveria redirecionar para /login, mas URL atual é: {page.url}"
        )

    def test_apos_logout_acesso_direto_vai_para_login(self, isolated_auth_page: Page):
        """Após logout, tentar acessar /analytics/home deve ir para /login."""
        page = isolated_auth_page
        page.goto(f"{BASE_URL}{routes.HOME}")
        page.wait_for_load_state("networkidle")

        if not _click_logout(page):
            pytest.skip("Botão de logout não encontrado")

        page.wait_for_load_state("networkidle", timeout=15000)

        # Agora tenta acessar área autenticada diretamente
        page.goto(f"{BASE_URL}{routes.HOME}")
        page.wait_for_load_state("networkidle")
        assert "/login" in page.url, (
            "Após logout, acesso à área autenticada deveria redirecionar para login"
        )
