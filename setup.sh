#!/bin/bash

echo "============================================"
echo "PDF AI Chatbot - Setup Script"
echo "============================================"
echo ""

echo "Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "Installing Tesseract OCR..."
if command -v apt-get &> /dev/null; then
    echo "Detected Debian/Ubuntu system"
    sudo apt-get update
    sudo apt-get install -y tesseract-ocr
elif command -v brew &> /dev/null; then
    echo "Detected macOS with Homebrew"
    brew install tesseract
else
    echo "Please install Tesseract manually:"
    echo "  - Linux: sudo apt-get install tesseract-ocr"
    echo "  - macOS: brew install tesseract"
    echo "  - Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki"
fi

echo ""
echo "Creating .env file..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo ".env file created. Please edit it with your GROQ_API_KEY"
else
    echo ".env file already exists"
fi

echo ""
echo "============================================"
echo "Setup complete!"
echo "============================================"
echo ""
echo "To run the app:"
echo "  1. Make sure your GROQ_API_KEY is set in .env"
echo "  2. Run: streamlit run app.py"
echo ""
