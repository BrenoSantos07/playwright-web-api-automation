"""Perfis de regressao por role.

Cada role pode ter telas e fluxos diferentes. A suite usa esse arquivo para
validar apenas o que aquela role deve enxergar e executar.
"""

import os
import re
from dataclasses import dataclass

from pages import routes


@dataclass(frozen=True)
class RegressionProfile:
    name: str
    routes: list[tuple[str, str]]
    row_menu_cases: list[tuple[str, str]]
    forbidden_routes: list[tuple[str, str]]
    validate_control_panel_charger: bool = False
    validate_recharge_actions: bool = False
    validate_wallet_export: bool = False
    validate_invoice_operation: bool = False
    validate_invoice_establishment: bool = False
    validate_repasse_report: bool = False
    repasse_operation: str = ""
    repasse_establishment: str = ""


ADMIN_GERAL = RegressionProfile(
    name="admin_geral",
    routes=routes.PORTAL_ROUTES,
    row_menu_cases=[
        (routes.REPORT_WALLETS, "Relatorios - Carteiras"),
        (routes.REGISTRATION_ESTABLISHMENTS, "Cadastros - Estabelecimentos"),
        (routes.REGISTRATION_VEHICLES, "Cadastros - Veiculos"),
    ],
    forbidden_routes=[],
    validate_control_panel_charger=True,
    validate_recharge_actions=True,
    validate_wallet_export=True,
    validate_invoice_operation=True,
    validate_invoice_establishment=True,
    validate_repasse_report=True,
    repasse_operation="DEMO OPERATION 01",
    repasse_establishment="DEMO OPERATION 01",
)


ADMIN_OPERACAO = RegressionProfile(
    name="admin_operacao",
    # Sem Cadastros - Tarifas da Recarga: essa role e presa a uma unica operacao,
    # entao nao existe lista generica de tarifas para ela, so a tarifa da propria
    # operacao (URL especifica por conta, ex: /tariffs/edit/137), o que nao da
    # para testar de forma generica igual as demais rotas.
    routes=[
        (routes.HOME, "Home"),
        (routes.CONTROL_PANEL, "Painel de Controle"),
        (routes.REPORT_RECHARGES, "Relatorios - Recargas"),
        (routes.INVOICES_OPERATIONS, "Faturas - Operacoes"),
        (routes.INVOICES_ESTABLISHMENTS, "Faturas - Estabelecimentos"),
        (routes.REGISTRATION_VEHICLES, "Cadastros - Veiculos"),
        (routes.REGISTRATION_USERS, "Cadastros - Usuarios"),
        (routes.REGISTRATION_IDLE_FEES, "Cadastros - Taxas de Ociosidade"),
        (routes.SETTINGS_PASSWORD, "Configuracoes - Senha"),
    ],
    row_menu_cases=[
        (routes.REGISTRATION_VEHICLES, "Cadastros - Veiculos"),
    ],
    forbidden_routes=[],
    validate_control_panel_charger=True,
    validate_recharge_actions=True,
    validate_invoice_operation=True,
    validate_invoice_establishment=True,
)


ADMIN_ESTABELECIMENTO = RegressionProfile(
    name="admin_estabelecimento",
    # Sem Cadastros - Tarifas da Recarga pelo mesmo motivo do admin_operacao:
    # conta presa a uma operacao/estabelecimento, sem lista generica de tarifas.
    routes=[
        (routes.HOME, "Home"),
        (routes.CONTROL_PANEL, "Painel de Controle"),
        (routes.REPORT_RECHARGES, "Relatorios - Recargas"),
        (routes.INVOICES_ESTABLISHMENTS, "Faturas - Estabelecimentos"),
        (routes.REGISTRATION_VEHICLES, "Cadastros - Veiculos"),
        (routes.REGISTRATION_IDLE_FEES, "Cadastros - Taxas de Ociosidade"),
        (routes.SETTINGS_PASSWORD, "Configuracoes - Senha"),
    ],
    row_menu_cases=[
        (routes.REGISTRATION_VEHICLES, "Cadastros - Veiculos"),
    ],
    forbidden_routes=[],
    validate_control_panel_charger=True,
    validate_recharge_actions=True,
    validate_invoice_establishment=True,
)


FINANCEIRO = RegressionProfile(
    name="financeiro",
    routes=[
        (routes.HOME, "Home"),
        (routes.REPORT_RECHARGES, "Relatorios - Recargas"),
    ],
    row_menu_cases=[],
    forbidden_routes=[],
    validate_recharge_actions=True,
    validate_repasse_report=True,
    repasse_operation="DEMO OPERATION 01",
    repasse_establishment="DEMO OPERATION 01",
)


PROFILES = {
    ADMIN_GERAL.name: ADMIN_GERAL,
    ADMIN_OPERACAO.name: ADMIN_OPERACAO,
    ADMIN_ESTABELECIMENTO.name: ADMIN_ESTABELECIMENTO,
    FINANCEIRO.name: FINANCEIRO,
}


def _missing_routes(allowed_routes: list[tuple[str, str]]) -> list[tuple[str, str]]:
    allowed_paths = {path for path, _ in allowed_routes}
    return [(path, name) for path, name in routes.PORTAL_ROUTES if path not in allowed_paths]


ADMIN_OPERACAO_FORBIDDEN = _missing_routes(ADMIN_OPERACAO.routes)
ADMIN_ESTABELECIMENTO_FORBIDDEN = _missing_routes(ADMIN_ESTABELECIMENTO.routes)
FINANCEIRO_FORBIDDEN = _missing_routes(FINANCEIRO.routes)

PROFILES["admin_operacao"] = RegressionProfile(
    **{
        **ADMIN_OPERACAO.__dict__,
        "forbidden_routes": ADMIN_OPERACAO_FORBIDDEN,
    }
)
PROFILES["admin_estabelecimento"] = RegressionProfile(
    **{
        **ADMIN_ESTABELECIMENTO.__dict__,
        "forbidden_routes": ADMIN_ESTABELECIMENTO_FORBIDDEN,
    }
)
PROFILES["financeiro"] = RegressionProfile(
    **{
        **FINANCEIRO.__dict__,
        "forbidden_routes": FINANCEIRO_FORBIDDEN,
    }
)


def current_profile() -> RegressionProfile:
    requested = os.getenv("REGRESSION_PROFILE") or os.getenv("ROLE_NAME") or "admin_geral"
    profile_key = _slug(requested)
    if profile_key in PROFILES:
        return PROFILES[profile_key]

    available = ", ".join(sorted(PROFILES))
    raise ValueError(
        f"Perfil de regressao nao cadastrado: {requested}. "
        f"Use REGRESSION_PROFILE com um destes valores: {available}"
    )


def profile_route_ids(profile: RegressionProfile) -> list[str]:
    return [name for _, name in profile.routes]


def profile_row_menu_ids(profile: RegressionProfile) -> list[str]:
    return [name.split(" - ")[-1] for _, name in profile.row_menu_cases]


def profile_forbidden_route_ids(profile: RegressionProfile) -> list[str]:
    return [name for _, name in profile.forbidden_routes]


def skip_if_disabled(enabled: bool, reason: str) -> None:
    if not enabled:
        import pytest

        pytest.skip(reason)


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")
