@echo off
chcp 65001 >nul
where py >nul 2>nul
if errorlevel 1 (
  echo Instale o Python para executar este programa.
  echo https://www.python.org/downloads/
  pause
  exit /b 1
)
py calendario_folgas.py
