@echo off
if "%~1"=="" (
    echo Informe a role que deseja testar.
    echo Exemplo: run_role_regression.bat admin_estabelecimento
    echo Exemplo com perfil separado: run_role_regression.bat estab_qa admin_estabelecimento
    exit /b 1
)

set ROLE_NAME=%~1
if not "%~2"=="" set REGRESSION_PROFILE=%~2

call run_all_tests.bat
