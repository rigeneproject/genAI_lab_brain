@echo off
rem Avvia Lab Studio (installa le dipendenze al primo avvio).
cd /d "%~dp0"
if not exist "node_modules\electron\dist\electron.exe" (
  echo Prima installazione delle dipendenze di Lab Studio...
  call npm install || (echo Installazione fallita. Serve Node.js: https://nodejs.org & pause & exit /b 1)
)
start "" "%~dp0node_modules\electron\dist\electron.exe" "%~dp0."
