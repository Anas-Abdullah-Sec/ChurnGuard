@echo off
cd /d "%~dp0"
echo Starting ChurnGuard by Anas Abdullah...
start "" http://localhost:8501
streamlit run app.py --server.headless true --server.port 8501
pause