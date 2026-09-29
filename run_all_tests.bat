@echo off
echo ============================================
echo    PORTAL EV - REGRESSIVO COMPLETO 
echo ============================================
echo.

REM Este e o comando principal para validar o portal sem acompanhamento manual.
REM Ele roda a regressao nova, com fluxos criticos e validacoes estaveis.
if not defined ROLE_NAME set ROLE_NAME=admin_geral
if not defined REGRESSION_PROFILE set REGRESSION_PROFILE=%ROLE_NAME%
set HEADLESS=true
set SLOW_MO=0

echo [INFO] Login/role em teste: %ROLE_NAME%
echo [INFO] Perfil de regressao: %REGRESSION_PROFILE%
echo.

call .venv\Scripts\activate.bat

if not exist "reports" mkdir reports
if not exist "reports\screenshots" mkdir reports\screenshots
if not exist "reports\downloads" mkdir reports\downloads

pytest tests/test_09_portal_regression.py tests/test_10_forbidden_routes.py --html="reports/regression_report_%ROLE_NAME%.html" --self-contained-html -v --tb=short
set TEST_EXIT_CODE=%ERRORLEVEL%

echo.
echo ============================================
echo Relatorio gerado em: reports\regression_report_%ROLE_NAME%.html
echo ============================================

if "%TEST_EXIT_CODE%"=="0" (
    echo RESULTADO: REGRESSIVO APROVADO
) else (
    echo RESULTADO: REGRESSIVO COM FALHA
)
echo ============================================
echo.

start "" "reports\regression_report_%ROLE_NAME%.html"
pause
exit /b %TEST_EXIT_CODE%
