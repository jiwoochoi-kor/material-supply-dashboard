@echo off
echo [INFO] Installing dependencies...
python -m pip install pandas streamlit openpyxl plotly

echo [INFO] Starting Dashboard...
python -m streamlit run app.py
pause
