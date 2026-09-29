"""Rotas usadas nos testes do portal.

Manter as URLs em um lugar so facilita manutencao:
se uma rota mudar no portal, ajuste aqui e os Page Objects continuam claros.
"""

HOME = "/analytics/home"
LOGIN = "/login"
CONTROL_PANEL = "/control_panel"

REPORT_RECHARGES = "/recharges"
REPORT_LOGS = "/logs"
REPORT_WALLETS = "/wallets"

ANALYTICS_STRATEGIC = "/analytics/strategic"
ANALYTICS_MAINTENANCE = "/analytics/maintenance"
ANALYTICS_OPERATIONAL = "/analytics/operational"

INVOICES_OPERATIONS = "/invoices/operation"
INVOICES_ESTABLISHMENTS = "/invoices/establishment"

REGISTRATION_OPERATIONS = "/operations"
REGISTRATION_ESTABLISHMENTS = "/establishments"
REGISTRATION_CHARGERS = "/chargers"
REGISTRATION_VEHICLES = "/vehicles"
REGISTRATION_USERS = "/users"
REGISTRATION_VOUCHERS = "/voucher"
REGISTRATION_TARIFFS = "/tariffs"
REGISTRATION_IDLE_FEES = "/idleness"

SETTINGS_VEHICLE_MODELS = "/model"
SETTINGS_PASSWORD = "/password"

# Telas novas, ainda so em QA (nao subiram pra producao). Rotas mantidas aqui
# para os Page Objects/testes ja prontos, mas de propositado fora de
# PORTAL_ROUTES ate irem pra producao.
DISTRIBUTORS = "/distributors"
ENERGY_TARIFFS = "/energy-tariffs"
FLAGS = "/flags"


# Rotas principais usadas pela regressao transversal.
# O segundo valor aparece no relatorio do pytest.
PORTAL_ROUTES = [
    (HOME, "Home"),
    (CONTROL_PANEL, "Painel de Controle"),
    (REPORT_RECHARGES, "Relatorios - Recargas"),
    (REPORT_LOGS, "Relatorios - Logs"),
    (REPORT_WALLETS, "Relatorios - Carteiras"),
    # Analytics (Estrategico/Manutencao/Operacional) fora da regressao por ora:
    # relatorios Power BI embutidos, em mudanca no momento da escrita deste teste.
    (INVOICES_OPERATIONS, "Faturas - Operacoes"),
    (INVOICES_ESTABLISHMENTS, "Faturas - Estabelecimentos"),
    (REGISTRATION_OPERATIONS, "Cadastros - Operacoes"),
    (REGISTRATION_ESTABLISHMENTS, "Cadastros - Estabelecimentos"),
    (REGISTRATION_CHARGERS, "Cadastros - Carregadores"),
    (REGISTRATION_VEHICLES, "Cadastros - Veiculos"),
    (REGISTRATION_USERS, "Cadastros - Usuarios"),
    (REGISTRATION_VOUCHERS, "Cadastros - Vouchers"),
    (REGISTRATION_TARIFFS, "Cadastros - Tarifas da Recarga"),
    (REGISTRATION_IDLE_FEES, "Cadastros - Taxas de Ociosidade"),
    (SETTINGS_VEHICLE_MODELS, "Configuracoes - Modelos de Veiculo"),
    (SETTINGS_PASSWORD, "Configuracoes - Senha"),
]
