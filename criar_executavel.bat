@echo off
setlocal
cd /d "%~dp0"

if not exist venv (
    py -m venv venv
)

call venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt

rmdir /s /q build 2>nul
rmdir /s /q dist 2>nul

auto-py-to-exe --version >nul 2>&1
if errorlevel 1 (
    pyinstaller --noconfirm --clean --onefile --windowed --name Controle-de-Gastos app.py
) else (
    pyinstaller --noconfirm --clean --onefile --windowed --name Controle-de-Gastos app.py
)

copy /Y financeiro.json dist\financeiro.json >nul

echo.
echo ============================================
echo Executavel criado em:
echo dist\Controle-de-Gastos.exe
echo ============================================
pause
