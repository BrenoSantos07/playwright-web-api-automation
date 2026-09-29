"""
Fronteira de permissao entre roles.

Valida que uma role nao consegue abrir, via URL direta, uma tela fora do seu
escopo (as rotas que sobram da comparacao entre PORTAL_ROUTES e a lista de
rotas permitidas de cada perfil, ja calculada em role_profiles.py).

Usa isolated_auth_page (contexto proprio, criado a partir do storage_state
salvo em disco) em vez do fixture page compartilhado: o portal, ao negar uma
rota fora do escopo, tanto pode redirecionar para uma tela permitida quanto
derrubar a sessao inteira e forcar novo login (comportamento observado nos
dois casos, ex.: /tariffs para admin_operacao). Se isso acontecesse no
contexto compartilhado, derrubaria todos os testes seguintes da suite.
"""

import pytest
from playwright.sync_api import Page

from conftest import BASE_URL
from tests.support.role_profiles import current_profile, profile_forbidden_route_ids


PROFILE = current_profile()


@pytest.mark.regression
@pytest.mark.security
@pytest.mark.parametrize(
    "route, route_name",
    PROFILE.forbidden_routes,
    ids=profile_forbidden_route_ids(PROFILE),
)
def test_role_cannot_access_forbidden_route(isolated_auth_page: Page, route: str, route_name: str):
    """Acesso direto a uma rota fora do escopo nao pode expor a tela protegida."""
    page = isolated_auth_page
    page.goto(f"{BASE_URL}{route}")
    page.wait_for_load_state("networkidle", timeout=15000)

    assert route not in page.url, (
        f"{PROFILE.name} conseguiu acessar {route_name} ({route}), fora do seu escopo."
    )
