@echo off
setlocal
set "PYTHONUTF8=1"
if exist "D:\CodexRuntimes\socho-android\qr\segno" set "PYTHONPATH=D:\CodexRuntimes\socho-android\qr"
py -3 "%~dp0share_demo.py"
if errorlevel 1 pause
