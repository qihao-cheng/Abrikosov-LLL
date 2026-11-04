@echo off
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0quartz.ps1" build
if errorlevel 1 pause
