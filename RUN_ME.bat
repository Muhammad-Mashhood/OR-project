@echo off
echo ========================================
echo    PUBLIC LIBRARY OR PROJECT
echo ========================================
echo.
echo Starting Streamlit application...
echo.
echo The app will open in your browser at:
echo http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

cd /d "%~dp0src"
python -m streamlit run streamlit_app.py

pause
