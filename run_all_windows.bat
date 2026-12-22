@echo off
REM Run this file from the project root after creating each app's venv.
start "BE App 1 - 8001" cmd /k "call be_app1\venv\Scripts\activate && uvicorn be_app1.main:app --reload --port 8001"
start "BE App 2 - 8002" cmd /k "call be_app2\venv\Scripts\activate && uvicorn be_app2.main:app --reload --port 8002"
start "BE App 3 - 8003" cmd /k "call be_app3\venv\Scripts\activate && uvicorn be_app3.main:app --reload --port 8003"
start "BE App 4 - 8004" cmd /k "call be_app4\venv\Scripts\activate && uvicorn be_app4.main:app --reload --port 8004"
start "BE App 5 - 8005" cmd /k "call be_app5\venv\Scripts\activate && uvicorn be_app5.main:app --reload --port 8005"
