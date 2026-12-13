@echo off
cd /d %~dp0
echo Starting Movie Mining project...
start "" http://localhost:4300
python server.py
if errorlevel 1 py server.py
pause
