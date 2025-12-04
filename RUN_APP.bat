@echo off
REM Quick Start Script for Library OR Application
echo ========================================
echo Public Library Resource Allocation System
echo ========================================
echo.
echo Starting Streamlit application...
echo.
echo The app will open in your browser at: http://localhost:8501
echo.
echo To stop the app: Press Ctrl+C in this window
echo.
echo ----------------------------------------
echo.

cd /d "%~dp0src"
python -m streamlit run streamlit_app.py --server.headless true

pause
