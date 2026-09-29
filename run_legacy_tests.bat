@echo off
echo ============================================
echo    PORTAL EV - TESTES ANTIGOS / LEGADO
echo ============================================
echo.

REM Este comando roda todos os testes antigos tambem.
REM Use apenas para manutencao, pois alguns seletores ainda precisam ajuste.
set HEADLESS=false
set SLOW_MO=200

call .venv\Scripts\activate.bat

if not exist "reports" mkdir reports
if not exist "reports\screenshots" mkdir reports\screenshots
if not exist "reports\downloads" mkdir reports\downloads

pytest tests/ --html=reports/legacy_report.html --self-contained-html -v --tb=short
set TEST_EXIT_CODE=%ERRORLEVEL%

echo.
echo ============================================
echo Relatorio legado gerado em: reports\legacy_report.html
echo ============================================
echo.

start reports\legacy_report.html
pause
exit /b %TEST_EXIT_CODE%
