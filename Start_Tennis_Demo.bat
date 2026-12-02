@echo off
cd /d "%~dp0"
echo ============================================================
echo   UDACITY DRLND - Tennis MADDPG 3D Live-Demo
echo ============================================================
if not exist ".\.venv\Scripts\python.exe" (
    echo Erstelle virtuelle Python-Umgebung (.venv) und installiere Pakete...
    python -m venv .venv
    ".\.venv\Scripts\python.exe" -m pip install torch --index-url https://download.pytorch.org/whl/cpu
    ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
)
echo.
".\.venv\Scripts\python.exe" play_tennis.py --episodes 5
echo.
pause
