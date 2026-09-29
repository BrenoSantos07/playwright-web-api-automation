@echo off
echo ============================================
echo    PORTAL EV - Suite Regressiva VISUAL
echo ============================================
echo.

REM Este modo abre o navegador para acompanhar os testes rodando.
if not defined ROLE_NAME set ROLE_NAME=admin_geral
if not defined REGRESSION_PROFILE set REGRESSION_PROFILE=%ROLE_NAME%
set HEADLESS=false
set SLOW_MO=800

echo [INFO] Modo visual ativado: navegador aberto, cliques mais lentos.
echo [INFO] HEADLESS=%HEADLESS% / SLOW_MO=%SLOW_MO%
echo [INFO] Login/role em teste: %ROLE_NAME%
echo [INFO] Perfil de regressao: %REGRESSION_PROFILE%
echo.

call .venv\Scripts\activate.bat

if not exist "reports" mkdir reports
if not exist "reports\screenshots" mkdir reports\screenshots
if not exist "reports\downloads" mkdir reports\downloads

REM Para rodar os testes antigos (test_02 a test_08), use run_legacy_tests.bat.
pytest tests/test_09_portal_regression.py tests/test_10_forbidden_routes.py --html="reports/regression_report_%ROLE_NAME%.html" --self-contained-html -v --tb=short

echo.
echo ============================================
echo Relatorio gerado em: reports\regression_report_%ROLE_NAME%.html
echo ============================================
echo.

start "" "reports\regression_report_%ROLE_NAME%.html"
pause
