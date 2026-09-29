@echo off
echo ============================================
echo    PORTAL EV - REGRESSIVO MULTI-ROLE
echo ============================================
echo.

call .venv\Scripts\activate.bat

if not exist "reports" mkdir reports
if not exist "reports\screenshots" mkdir reports\screenshots
if not exist "reports\downloads" mkdir reports\downloads

set HEADLESS=true
set SLOW_MO=0
set TESTS=tests\test_09_portal_regression.py tests\test_10_forbidden_routes.py

set ROLE_NAME=admin_geral
echo [INFO] Rodando role: %ROLE_NAME%
pytest %TESTS% --html="reports/regression_report_%ROLE_NAME%.html" --self-contained-html -v --tb=short
set EXIT_ADMIN_GERAL=%ERRORLEVEL%

set ROLE_NAME=admin_operacao
echo [INFO] Rodando role: %ROLE_NAME%
pytest %TESTS% --html="reports/regression_report_%ROLE_NAME%.html" --self-contained-html -v --tb=short
set EXIT_ADMIN_OPERACAO=%ERRORLEVEL%

set ROLE_NAME=admin_estabelecimento
echo [INFO] Rodando role: %ROLE_NAME%
pytest %TESTS% --html="reports/regression_report_%ROLE_NAME%.html" --self-contained-html -v --tb=short
set EXIT_ADMIN_ESTABELECIMENTO=%ERRORLEVEL%

set ROLE_NAME=financeiro
echo [INFO] Rodando role: %ROLE_NAME%
pytest %TESTS% --html="reports/regression_report_%ROLE_NAME%.html" --self-contained-html -v --tb=short
set EXIT_FINANCEIRO=%ERRORLEVEL%

echo.
echo ============================================
echo Resultado admin_geral:            %EXIT_ADMIN_GERAL%
echo Resultado admin_operacao:         %EXIT_ADMIN_OPERACAO%
echo Resultado admin_estabelecimento:  %EXIT_ADMIN_ESTABELECIMENTO%
echo Resultado financeiro:             %EXIT_FINANCEIRO%
echo ============================================
echo Relatorios em reports\regression_report_<role>.html
echo ============================================
echo.

pause

if not "%EXIT_ADMIN_GERAL%"=="0" exit /b %EXIT_ADMIN_GERAL%
if not "%EXIT_ADMIN_OPERACAO%"=="0" exit /b %EXIT_ADMIN_OPERACAO%
if not "%EXIT_ADMIN_ESTABELECIMENTO%"=="0" exit /b %EXIT_ADMIN_ESTABELECIMENTO%
exit /b %EXIT_FINANCEIRO%
