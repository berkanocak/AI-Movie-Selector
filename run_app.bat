@echo off
setlocal
cd /d "%~dp0"

REM 1) Sanal ortam yoksa oluştur
if not exist ".venv\Scripts\python.exe" (
  echo [INFO] Creating virtual environment...
  py -3 -m venv .venv
)

REM 2) Sanal ortam python'u kullan
set "PY=.venv\Scripts\python.exe"

REM 3) Gereken paketler kurulu mu? Degilse kur
echo [INFO] Installing requirements...
"%PY%" -m pip install --upgrade pip >nul
"%PY%" -m pip install -r requirements.txt

REM 4) Uygulamayi baslat
echo [INFO] Starting app...
"%PY%" -m streamlit run app_streamlit.py

endlocal