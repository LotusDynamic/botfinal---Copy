@echo off
REM Launch ngrok in a new console window
start cmd /k ngrok\ngrok http 5000
py main.py