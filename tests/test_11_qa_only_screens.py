"""
Test 11 — Telas novas, ainda so em QA (Distribuidoras, Tarifas de Energia, Bandeiras)

Essas 3 telas (/distributors, /energy-tariffs, /flags) ainda nao subiram pra
producao. O codigo abaixo ja foi validado ao vivo contra o ambiente de QA,
mas fica comentado de proposito ate a feature ir pra producao — descomentar
este arquivo quando isso acontecer.
"""
# import pytest
# from playwright.sync_api import Page
#
# from pages.registrations.registrations_page import (
#     RegistrationsDistributorsPage,
#     RegistrationsEnergyTariffsPage,
#     RegistrationsFlagsPage,
# )
# from tests.support.portal_regression import assert_backend_responses_ok, capture_backend_responses
#
#
# @pytest.mark.smoke
# class TestCadastrosDistribuidoras:
#
#     def test_page_loads(self, page: Page):
#         """Cadastros > Distribuidoras deve carregar."""
#         p = RegistrationsDistributorsPage(page)
#         p.goto()
#         p.assert_page_loaded()
#
#     def test_fab_button_visible(self, page: Page):
#         """Botão '+' deve estar visível."""
#         p = RegistrationsDistributorsPage(page)
#         p.goto()
#         p.assert_fab_visible()
#
#     def test_table_columns_visible(self, page: Page):
#         """Colunas: Razão Social, Nome Fantasia, CNPJ, Estado, Status."""
#         p = RegistrationsDistributorsPage(page)
#         p.goto()
#         p.assert_table_columns_visible()
#
#     def test_table_has_data(self, page: Page):
#         """Tabela deve ter pelo menos 1 distribuidora."""
#         p = RegistrationsDistributorsPage(page)
#         p.goto()
#         p.assert_table_has_data()
#
#     def test_click_distributor_opens_detail_without_api_errors(self, page: Page):
#         """Clicar numa distribuidora deve abrir o detalhe sem erro de API por tras."""
#         p = RegistrationsDistributorsPage(page)
#         p.goto()
#         with capture_backend_responses(page) as responses:
#             p.click_first_row()
#             p.assert_detail_page_loaded()
#             page.wait_for_timeout(1500)
#         assert_backend_responses_ok(responses, "Cadastros - Distribuidoras: abrir detalhe")
#
#     def test_create_modal_opens(self, page: Page):
#         """Clicar no '+' deve abrir modal/formulário de criação."""
#         p = RegistrationsDistributorsPage(page)
#         p.goto()
#         p.open_create_modal()
#         p.assert_create_modal_open()
#         p.close_create_modal()
#
#
# @pytest.mark.smoke
# class TestCadastrosTarifasEnergia:
#
#     def test_page_loads(self, page: Page):
#         """Cadastros > Inputs Mensais > Tarifas deve carregar."""
#         p = RegistrationsEnergyTariffsPage(page)
#         p.goto()
#         p.assert_page_loaded()
#
#     def test_fab_button_visible(self, page: Page):
#         """Botão '+' deve estar visível."""
#         p = RegistrationsEnergyTariffsPage(page)
#         p.goto()
#         p.assert_fab_visible()
#
#     def test_table_columns_visible(self, page: Page):
#         """Colunas: Mês de Referência, Distribuidora, Próximo Reajuste."""
#         p = RegistrationsEnergyTariffsPage(page)
#         p.goto()
#         p.assert_table_columns_visible()
#
#     def test_table_has_data(self, page: Page):
#         """Tabela deve ter pelo menos 1 tarifa de energia."""
#         p = RegistrationsEnergyTariffsPage(page)
#         p.goto()
#         p.assert_table_has_data()
#
#     def test_click_tariff_opens_detail_without_api_errors(self, page: Page):
#         """Clicar numa tarifa deve abrir o detalhe sem erro de API por tras."""
#         p = RegistrationsEnergyTariffsPage(page)
#         p.goto()
#         with capture_backend_responses(page) as responses:
#             p.click_first_row()
#             p.assert_detail_page_loaded()
#             page.wait_for_timeout(1500)
#         assert_backend_responses_ok(responses, "Cadastros - Tarifas de Energia: abrir detalhe")
#
#     def test_create_modal_opens(self, page: Page):
#         """Clicar no '+' deve abrir modal/formulário de criação."""
#         p = RegistrationsEnergyTariffsPage(page)
#         p.goto()
#         p.open_create_modal()
#         p.assert_create_modal_open()
#         p.close_create_modal()
#
#
# @pytest.mark.smoke
# class TestCadastrosBandeiras:
#
#     def test_page_loads(self, page: Page):
#         """Cadastros > Inputs Mensais > Bandeiras deve carregar."""
#         p = RegistrationsFlagsPage(page)
#         p.goto()
#         p.assert_page_loaded()
#
#     def test_fab_button_visible(self, page: Page):
#         """Botão '+' deve estar visível."""
#         p = RegistrationsFlagsPage(page)
#         p.goto()
#         p.assert_fab_visible()
#
#     def test_table_columns_visible(self, page: Page):
#         """Colunas: Mês de Referência, Bandeira, Valor, Data de Reajuste."""
#         p = RegistrationsFlagsPage(page)
#         p.goto()
#         p.assert_table_columns_visible()
#
#     def test_table_has_data(self, page: Page):
#         """Tabela deve ter pelo menos 1 bandeira."""
#         p = RegistrationsFlagsPage(page)
#         p.goto()
#         p.assert_table_has_data()
#
#     def test_click_flag_opens_detail_without_api_errors(self, page: Page):
#         """Clicar numa bandeira deve abrir o detalhe sem erro de API por tras."""
#         p = RegistrationsFlagsPage(page)
#         p.goto()
#         with capture_backend_responses(page) as responses:
#             p.click_first_row()
#             p.assert_detail_page_loaded()
#             page.wait_for_timeout(1500)
#         assert_backend_responses_ok(responses, "Cadastros - Bandeiras: abrir detalhe")
#
#     def test_create_modal_opens(self, page: Page):
#         """Clicar no '+' deve abrir modal/formulário de criação."""
#         p = RegistrationsFlagsPage(page)
#         p.goto()
#         p.open_create_modal()
#         p.assert_create_modal_open()
#         p.close_create_modal()
