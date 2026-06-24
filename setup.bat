@echo off
echo ============================================
echo PDF AI Chatbot - Setup Script
echo ============================================
echo.

echo Creating Python virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo Creating .env file...
if not exist .env (
    copy .env.example .env
    echo .env file created. Please edit it with your GROQ_API_KEY
) else (
    echo .env file already exists
)

echo.
echo ============================================
echo Setup complete!
echo ============================================
echo.
echo To run the app:
echo 1. Make sure your GROQ_API_KEY is set in .env
echo 2. Run: streamlit run app.py
echo.
echo For Tesseract OCR installation:
echo Download from: https://github.com/UB-Mannheim/tesseract/wiki
echo.
pause
