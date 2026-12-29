@echo off
chcp 65001 >nul
title Criar Calendario de Folgas 2x2
echo ==========================================
echo   CRIANDO O EXECUTAVEL DO CALENDARIO 2x2
echo ==========================================
echo.
where py >nul 2>nul
if errorlevel 1 (
  echo Python nao foi encontrado neste computador.
  echo Instale o Python em https://www.python.org/downloads/
  echo Durante a instalacao, marque "Add Python to PATH".
  pause
  exit /b 1
)
echo Instalando o empacotador PyInstaller...
py -m pip install --upgrade pyinstaller
if errorlevel 1 (
  echo Nao foi possivel instalar o PyInstaller.
  pause
  exit /b 1
)
echo.
echo Gerando o arquivo EXE...
py -m PyInstaller --onefile --windowed --clean --name Calendario_Folgas_2x2 calendario_folgas.py
if errorlevel 1 (
  echo Ocorreu um erro ao gerar o executavel.
  pause
  exit /b 1
)
echo.
echo PRONTO! O programa esta na pasta dist.
echo Abra dist\Calendario_Folgas_2x2.exe
pause
