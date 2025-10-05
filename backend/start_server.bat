@echo off
echo 正在启动语音合成服务...
cd /d %~dp0
call python app.py
pause