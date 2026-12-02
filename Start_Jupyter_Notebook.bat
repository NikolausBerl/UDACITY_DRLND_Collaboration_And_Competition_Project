@echo off
cd /d "%~dp0"
echo ============================================================
echo   Starte Jupyter Notebook auf Ihrem Windows-Desktop...
echo   (Zum Beenden dieses Fenster schliessen oder Strg+C druecken)
echo ============================================================
if not exist ".\.venv\Scripts\python.exe" (
    echo Erstelle virtuelle Python-Umgebung (.venv) und installiere Pakete...
    python -m venv .venv
    ".\.venv\Scripts\python.exe" -m pip install torch --index-url https://download.pytorch.org/whl/cpu
    ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
)
if not exist ".\Tennis_Windows_x86_64\Tennis.exe" (
    ".\.venv\Scripts\python.exe" -c "from play_tennis import find_tennis_executable; find_tennis_executable()"
)
echo.
".\.venv\Scripts\python.exe" -m notebook
pause
