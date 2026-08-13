@echo off
setlocal

call .\parse_args.bat %*
:: Exit due to passing -h --help -? /? flag
if errorlevel 3 exit /b 0

if not exist "_compiler" ( mkdir _compiler )
pushd _compiler

call "../_build/host-deps/cmake/bin/cmake.exe" -G "Visual Studio 16 2019" -DHOUDINI_VER=%HOUDINI_VER% ../
if errorlevel 1 goto cmakeError

:Success
exit /B 0

:cmakeError
echo Error generating projects
exit /B 1

