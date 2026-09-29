# Portal EV — Suite de Regressão QA

Suite de automação de regressão para o painel administrativo web de um portal
de gestão de recarga de veículos elétricos, usando Python, Pytest e Playwright.
Projeto de portfólio baseado num trabalho real de QA, com nomes de
empresa/URLs/credenciais removidos.

A suite roda em 4 perfis de acesso diferentes (roles), valida que as
principais telas continuam abrindo, que os menus e ações de negócio
respondem, e que nenhuma chamada de API por trás de uma ação retorna erro —
não só que a tela "parece" ter carregado.

## Destaques técnicos

- **Page Object Model** completo, com uma role-parametrizada em cima de um
  perfil por role (`tests/support/role_profiles.py`) para cobrir 4 perfis de
  usuário com o mesmo conjunto de testes.
- **Checagem de status de API**, não só de UI: intercepta as respostas de
  rede durante uma ação (download, geração de relatório, abrir detalhe) e
  falha o teste se o backend retornar erro, mesmo que a tela não mostre nada
  visivelmente errado — pegou bugs reais de backend que passariam
  despercebidos numa checagem só visual.
- **Teste de fronteira de permissão** (`test_10_forbidden_routes.py`): para
  cada role, tenta acessar via URL direta toda rota fora do seu perfil e
  garante que nunca abre.
- Suite organizada em testes legados por tela (mais detalhados) e uma
  regressão transversal parametrizada por role (mais rápida, usada como gate
  de release).

## Instalacao inicial (uma vez so)

```bat
python -m venv .venv
call .venv\Scripts\activate.bat
pip install -r requirements.txt
playwright install chromium
```

Depois copie `.env.example` para `.env` e preencha as credenciais reais de cada
role (ver secao "Configurar roles" abaixo).

## Como rodar

Comando principal — valida a role padrao (Admin Geral), sem abrir o navegador:

```bat
run_all_tests.bat
```

Para rodar uma role especifica:

```bat
run_role_regression.bat admin_operacao
```

Roles cadastradas: `admin_geral`, `admin_operacao`, `admin_estabelecimento`, `financeiro`.

Para rodar as 4 roles de uma vez, cada uma com seu proprio relatorio:

```bat
run_all_roles_regression.bat
```

Para acompanhar visualmente, com o navegador aberto e os cliques mais lentos:

```bat
run_visible.bat
```

ou, para uma role especifica:

```bat
set ROLE_NAME=financeiro
run_visible.bat
```

Para rodar tambem os testes antigos por tela (`test_02` a `test_08`, ainda em
manutencao — podem falhar por seletor ou massa de dados desatualizados):

```bat
run_legacy_tests.bat
```

Para validacao de release, use sempre `run_all_tests.bat`, `run_role_regression.bat`
ou `run_all_roles_regression.bat` primeiro.

O relatorio HTML de cada execucao fica em `reports/regression_report_<role>.html`
e abre automaticamente no navegador ao final. Downloads gerados durante os testes
ficam em `reports/downloads`; screenshots de apoio ficam em `reports/screenshots`.

## Configurar roles

O login padrao continua sendo o Admin Geral, usando `EMAIL`, `PASSWORD` e
`TOTP_SECRET` no `.env`.

Para uma nova role, adicione no `.env` as credenciais com o nome da role em
maiusculo. Exemplo para `run_role_regression.bat admin_operacao`:

```env
EMAIL_ADMIN_OPERACAO=email_da_role
PASSWORD_ADMIN_OPERACAO=senha_da_role
TOTP_SECRET_ADMIN_OPERACAO=segredo_mfa_da_role
```

Cada role usa um arquivo de sessao separado em `reports/`, evitando misturar
o login do Admin Geral com o login de outro perfil.

Use o `.env.example` como modelo, mas mantenha as credenciais reais apenas no
`.env`.

Perfis de regressao cadastrados:

- `admin_geral`: valida o portal completo.
- `admin_operacao`: valida o painel e fluxos esperados para Admin de Operacao.
- `admin_estabelecimento`: valida o painel e fluxos esperados para Admin de Estabelecimento.
- `financeiro`: valida Home e Relatorios - Recargas, incluindo o relatorio de Repasse.

Se o nome da conta for diferente do perfil esperado, informe os dois valores:

```bat
run_role_regression.bat estab_qa admin_estabelecimento
```

Nesse caso, o login usa `EMAIL_ESTAB_QA`, `PASSWORD_ESTAB_QA` e
`TOTP_SECRET_ESTAB_QA`, mas os testes seguem o perfil `admin_estabelecimento`.

A matriz de telas e fluxos por perfil fica em:

```text
tests/support/role_profiles.py
```

## Estrutura do projeto

```text
pages/
  Page Objects: classes que representam as telas do portal.

pages/routes.py
  Lista central das rotas usadas nos testes.

tests/
  Cenarios de teste separados por area do portal.

tests/support/
  Funcoes de apoio para deixar os testes mais limpos.

conftest.py
  Configuracao do Playwright, login, sessao autenticada e fixtures do pytest.

pytest.ini
  Configuracao geral do pytest e do relatorio HTML.
```

## Testes principais

`tests/test_09_portal_regression.py`

Esse arquivo e a regressao transversal do portal. Ele verifica:

- se as rotas principais carregam;
- se a sessao continua autenticada;
- se nao apareceu tela de erro;
- se menus de tres pontos abrem;
- se acoes seguras, como filtro/data/exportacao, respondem;
- se exportacoes e downloads geram arquivo ou feedback na tela, sem erro.

Fluxos de negocio cobertos:

- Painel de Controle: abre um carregador e valida a tela de detalhes.
- Relatorios > Recargas: seleciona uma recarga e valida Gerar Relatorio, Gerar Fatura e Exportar CSV.
- Relatorios > Recargas: filtra por mes + Operacao + Estabelecimento e valida o relatorio de Repasse.
- Relatorios > Carteiras: valida Exportar CSV.
- Faturas > Operacoes: seleciona uma operacao e valida Baixar Fatura.
- Faturas > Estabelecimentos: seleciona um estabelecimento e valida Baixar Fatura quando ha massa disponivel.

`tests/test_10_forbidden_routes.py`

Teste de fronteira de permissao: para cada role, tenta acessar via URL direta
todas as rotas que nao pertencem ao seu perfil (calculadas automaticamente em
`role_profiles.py`, comparando com a lista completa do Admin Geral) e valida
que a tela protegida nunca chega a abrir. Roda em contexto isolado proprio
(`isolated_auth_page`), porque negar uma rota fora do escopo pode tanto
redirecionar para uma tela permitida quanto derrubar a sessao inteira — nos
dois casos o acesso foi negado, e isolar o contexto evita que isso derrube os
demais testes da suite.

## Boas praticas usadas

- Nao clicar em acoes destrutivas, como excluir, remover ou resetar.
- Usar Page Objects para reaproveitar metodos comuns.
- Guardar evidencias em `reports/`.
- Manter login/MFA centralizado no `conftest.py`.
- Evitar navegacao duplicada para reduzir refresh visual.

## Observacao

As credenciais e segredos devem ficar no arquivo `.env`, nunca direto nos testes.
