@echo off
title Salto do Heroi
echo Iniciando Salto do Heroi...
echo.

REM 
python --version >nul 2>&1
if errorlevel 1 (
    echo Python nao encontrado. Por favor, instale o Python.
    pause
    exit /b 1
)

REM 
cd /d "%~dp0"

REM 
python -c "import pgzero" >nul 2>&1
if errorlevel 1 (
    echo Instalando dependencias...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Erro ao instalar dependencias.
        pause
        exit /b 1
    )
)

REM 
echo Iniciando o jogo...
.\.venv\Scripts\python.exe main.py

REM 
if errorlevel 1 (
    echo.
    echo Erro ao executar o jogo.
    echo Tente executar: python main.py
    pause
)

echo.
echo Obrigado por jogar!
pause
