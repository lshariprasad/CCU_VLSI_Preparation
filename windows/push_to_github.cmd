@echo off
setlocal
if "%~1"=="" (
  echo Usage: windows\push_to_github.cmd "C:\path\to\extracted\portfolio_work_export"
  exit /b 2
)
set "PORTFOLIO_SOURCE=%~1"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0push_to_github.ps1"
exit /b %ERRORLEVEL%
