@echo off
echo Starting FastAPI development server with virtual environment...
venv\Scripts\python.exe -m uvicorn main:app --reload
pause
