@echo off
echo ========================================================
echo       Starting SpeakEase AI Research Platform
echo ========================================================
echo.
echo 1. Starting FastAPI Backend server on http://127.0.0.1:8000 ...
start "SpeakEase AI - Backend" cmd /k "python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload"

echo 2. Starting Frontend Vite server on http://localhost:5173 ...
cd frontend
start "SpeakEase AI - Frontend" cmd /k "npm run dev"
cd ..

echo.
echo Both servers are launching!
echo Frontend: http://localhost:5173
echo Backend API Docs: http://127.0.0.1:8000/docs
echo.
pause
