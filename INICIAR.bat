@echo off
REM ===========================================================================
REM  Sistema Academico Distribuido - inicializador (duplo-clique para rodar)
REM  Sobe os 3 microsservicos + a interface web e abre o navegador.
REM ===========================================================================
cd /d "%~dp0"

REM Tenta achar um Python real (ignorando o stub da Microsoft Store).
set "PY="
where py >nul 2>nul && set "PY=py"
if not defined PY (
  for /f "delims=" %%i in ('dir /b /o-n "%LOCALAPPDATA%\Programs\Python\Python3*\python.exe" 2^>nul') do (
    set "PY=%LOCALAPPDATA%\Programs\Python\%%i"
  )
)
if not defined PY set "PY=python"

echo Usando Python: %PY%
"%PY%" iniciar.py
pause
