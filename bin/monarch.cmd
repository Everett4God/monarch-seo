@echo off
rem monarch.cmd -- Windows launcher for Monarch SEO (PowerShell or Command Prompt)
rem Same commands as bin/monarch: monarch, monarch NAME, monarch --new NAME, monarch --root, monarch --update
rem Each start checks GitHub for a newer release and prints one line if there is one
rem (see bin/update-check; set MONARCH_NO_UPDATE_CHECK=1 to turn it off).
rem Put this folder on your user PATH once (see README), then open a new terminal.
setlocal
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
set "CLIENTS=%ROOT%\clients"
if "%~1"=="" goto list
if /i "%~1"=="--root" goto root
if /i "%~1"=="--new" goto new
if /i "%~1"=="--update" goto update
if not exist "%CLIENTS%\%~1\" (
  echo No client named '%~1'. Create it with: monarch --new %~1
  exit /b 1
)
rem Bring a client made by an older version up to date (silent when current)
call :findbash
if defined GBASH "%GBASH%" "%ROOT:\=/%/bin/init-client" --upgrade "%~1"
call :updatenotice
cd /d "%CLIENTS%\%~1"
call claude
exit /b
:list
call :banner
call :updatenotice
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
echo   monarch --update     Pull the latest Monarch release
exit /b 0
:root
call :updatenotice
cd /d "%ROOT%"
call claude
exit /b
:new
if "%~2"=="" (
  echo Usage: monarch --new client-name
  exit /b 1
)
call :findbash
if not defined GBASH (
  echo Git Bash not found. Install Git for Windows first, see step 1.
  exit /b 1
)
set "R=%ROOT:\=/%"
"%GBASH%" "%R%/bin/init-client" "%~2" || exit /b 1
call :updatenotice
cd /d "%CLIENTS%\%~2"
call claude
exit /b

:update
call :findbash
if not defined GBASH (
  echo Git Bash not found. Install Git for Windows first, see step 1.
  exit /b 1
)
"%GBASH%" "%ROOT:\=/%/bin/update-check" --update
exit /b

:updatenotice
rem One line when a newer Monarch release is out. Needs Git Bash; never blocks startup.
if not defined GBASH call :findbash
if defined GBASH "%GBASH%" "%ROOT:\=/%/bin/update-check" 2>nul
exit /b 0

:findbash
rem Sets GBASH to Git Bash's bash.exe, or leaves it empty if Git for Windows is missing.
set "GBASH="
if exist "%ProgramFiles%\Git\bin\bash.exe" set "GBASH=%ProgramFiles%\Git\bin\bash.exe"
if not defined GBASH if exist "%LOCALAPPDATA%\Programs\Git\bin\bash.exe" set "GBASH=%LOCALAPPDATA%\Programs\Git\bin\bash.exe"
if not defined GBASH for %%G in (git.exe) do if not "%%~$PATH:G"=="" if exist "%%~dp$PATH:G..\bin\bash.exe" set "GBASH=%%~dp$PATH:G..\bin\bash.exe"
exit /b 0

:banner
rem Startup banner: the Monarch eye, with version and counts beside it.
rem Color on Windows 10 and later; set NO_COLOR to get plain text.
set "ESC=" & set "G=" & set "L=" & set "T=" & set "C=" & set "P=" & set "B=" & set "N="
if not defined NO_COLOR for /f %%E in ('echo prompt $E^| cmd') do set "ESC=%%E"
if defined ESC (
  set "G=%ESC%[38;5;240m"
  set "L=%ESC%[38;5;252m"
  set "T=%ESC%[38;5;38m"
  set "C=%ESC%[38;5;45m"
  set "P=%ESC%[1;38;5;87m"
  set "B=%ESC%[1;38;5;38m"
  set "N=%ESC%[0m"
)
set "VER=unknown"
for /f "tokens=2" %%V in ('findstr /b /c:"**Version:**" "%ROOT%\CLAUDE.md" 2^>nul') do set "VER=%%V"
set "SKILLS=0"
for /f %%K in ('dir /s /b "%ROOT%\.claude\skills\SKILL.md" 2^>nul ^| find /c /v ""') do set "SKILLS=%%K"
set "NCLI=0"
for /f %%K in ('dir /b /ad "%CLIENTS%" 2^>nul ^| find /c /v ""') do set "NCLI=%%K"
echo.
echo %G% ,--                       --,%N%
echo %L%        .-'''''''''''-.%N%           %B%MONARCH SEO%N%
echo %L%     .-'    %T%.-----.%L%    '-.%N%        %G%-----------%N%
echo %L%   .'     %T%.'  %C%.-.%T%  '.%L%     '.%N%      version   %VER%
echo %L%  (      %T%(   %C%( %P%@%C% )%T%   )%L%      )%N%     skills    %SKILLS%
echo %L%   '.     %T%'.  %C%'-'%T%  .'%L%     .'%N%      clients   %NCLI%
echo %L%     '-.    %T%'-----'%L%    .-'%N%
echo %L%        '-...........-'%N%           %G%SEO skills for Claude Code%N%
echo %G% '--                       --'    by Everett4God%N%
echo.
exit /b 0
