@echo off
rem monarch.cmd -- Windows launcher for Monarch SEO (PowerShell or Command Prompt)
rem Same commands as bin/monarch: monarch, monarch NAME, monarch --new NAME, monarch --root
rem Put this folder on your user PATH once (see README), then open a new terminal.
setlocal
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
set "CLIENTS=%ROOT%\clients"
if "%~1"=="" goto list
if /i "%~1"=="--root" goto root
if /i "%~1"=="--new" goto new
if not exist "%CLIENTS%\%~1\" (
  echo No client named '%~1'. Create it with: monarch --new %~1
  exit /b 1
)
cd /d "%CLIENTS%\%~1"
call claude
exit /b
:list
echo Monarch SEO -- client launcher
echo.
if exist "%CLIENTS%\" (
  echo Clients:
  dir /b /ad "%CLIENTS%"
) else (
  echo No clients yet. Create one with: monarch --new client-name
)
echo.
echo   monarch NAME         Open a client in Claude Code
echo   monarch --new NAME   Create a new client and open it
echo   monarch --root       Open Monarch without a client
exit /b 0
:root
cd /d "%ROOT%"
call claude
exit /b
:new
if "%~2"=="" (
  echo Usage: monarch --new client-name
  exit /b 1
)
set "GBASH="
if exist "%ProgramFiles%\Git\bin\bash.exe" set "GBASH=%ProgramFiles%\Git\bin\bash.exe"
if not defined GBASH if exist "%LOCALAPPDATA%\Programs\Git\bin\bash.exe" set "GBASH=%LOCALAPPDATA%\Programs\Git\bin\bash.exe"
if not defined GBASH for %%G in (git.exe) do if not "%%~$PATH:G"=="" if exist "%%~dp$PATH:G..\bin\bash.exe" set "GBASH=%%~dp$PATH:G..\bin\bash.exe"
if not defined GBASH (
  echo Git Bash not found. Install Git for Windows first, see step 1.
  exit /b 1
)
set "R=%ROOT:\=/%"
"%GBASH%" "%R%/bin/init-client" "%~2" || exit /b 1
cd /d "%CLIENTS%\%~2"
call claude
