@echo off
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0quartz.ps1" serve -OpenBrowser
if errorlevel 1 pause
