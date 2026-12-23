@echo off
setlocal
cd /d "%~dp0"
if not exist "backend\requirements.txt" (
  echo Extract the complete ZIP archive before running this script.
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -m pip install -r backend\requirements.txt
if errorlevel 1 goto failed
if not defined PLANTUML_JAR if exist "%~dp0tools\plantuml.jar" set "PLANTUML_JAR=%~dp0tools\plantuml.jar"
echo Open http://127.0.0.1:8000 in your browser.
cd backend
"..\.venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8000
if errorlevel 1 goto failed
exit /b 0
:failed
echo Startup failed. Review the error above.
pause
exit /b 1
