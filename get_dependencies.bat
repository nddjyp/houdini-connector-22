@echo off
setlocal

call .\parse_args.bat %*
:: Exit due to passing -h --help -? /? flag
if errorlevel 3 exit /b 0

pushd "%~dp0"
mkdir .\_build

:: fetch
if not defined PACKMAN_PY_VER_INT set "PACKMAN_PY_VER_INT=%PY_VER_INT%"
echo .\repo.bat --set-token hdkversion:%HDK_PACKAGE_VER% --set-token pyver:py%PACKMAN_PY_VER_INT% --set-token usd_flavor:%USD_FLAVOR% build --fetch-only -r
.\repo.bat --set-token hdkversion:%HDK_PACKAGE_VER% --set-token pyver:py%PACKMAN_PY_VER_INT% --set-token usd_flavor:%USD_FLAVOR% build --fetch-only -r
if errorlevel 1 exit /B
