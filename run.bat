@echo off
title Prompt Optimizer Engine

echo.
echo  =========================================
echo   🪄  Prompt Optimizer Engine
echo  =========================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python not found.
    echo  Please install Python 3.10+ from https://python.org
    pause
    exit /b 1
)

for /f "tokens=2" %%v in ('python --version 2^>^&1') do set PYVER=%%v
echo  Python detected: %PYVER%

:: Install dependencies
echo.
echo  Installing dependencies...
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo  [ERROR] Failed to install dependencies.
    pause
    exit /b 1
)

echo  Dependencies ready.
echo.

:: API key hint
if "%ANTHROPIC_API_KEY%"=="" (
    echo  TIP: You can set your API key before launching:
    echo       set ANTHROPIC_API_KEY=sk-ant-...
    echo  Or paste it directly in the app sidebar.
    echo.
)

:: Launch
echo  Starting the app at http://localhost:8501
echo  Press Ctrl+C to stop.
echo.
streamlit run app.py --server.headless false
pause
