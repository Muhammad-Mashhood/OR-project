# Quick Start Script for Library OR Application
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Public Library Resource Allocation System" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting Streamlit application..." -ForegroundColor Yellow
Write-Host ""
Write-Host "The app will open in your browser at: http://localhost:8501" -ForegroundColor White
Write-Host ""
Write-Host "To stop the app: Press Ctrl+C" -ForegroundColor Red
Write-Host "----------------------------------------" -ForegroundColor Cyan
Write-Host ""

Set-Location -Path "$PSScriptRoot\src"
python -m streamlit run streamlit_app.py --server.headless true

Write-Host ""
Write-Host "App stopped." -ForegroundColor Yellow
Read-Host "Press Enter to exit"
