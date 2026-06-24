# 🚀 Quick Start Guide

Get your PDF AI Chatbot running in 5 minutes!

## Step 1: Install Dependencies

### Windows:
```bash
# Run the setup script
setup.bat
```

### macOS/Linux:
```bash
# Run the setup script
chmod +x setup.sh
./setup.sh
```

### Manual Installation:
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

## Step 2: Configure API Key

1. **Get Groq API Key**:
   - Visit https://console.groq.com
   - Click "API Keys" → "Create New API Key"
   - Copy the key

2. **Set Environment Variable**:
   ```bash
   # Create .env file
   cp .env.example .env
   
   # Edit .env with your key
   # On Windows: notepad .env
   # On Mac/Linux: nano .env
   ```

   Add your key:
   ```
   GROQ_API_KEY=your_api_key_here
   ```

## Step 3: Install OCR (Optional but Recommended)

For scanned PDFs, install Tesseract:

### Windows:
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer
3. Accept default installation path

### macOS:
```bash
brew install tesseract
```

### Linux:
```bash
sudo apt-get install tesseract-ocr
```

## Step 4: Run the App

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## Step 5: Test It Out!

1. **Upload a PDF**:
   - Click "Upload PDF files" in the sidebar
   - Select a PDF (any PDF works!)
   - Click "Process PDFs"

2. **Ask a Question**:
   - Type your question in the chat box
   - Press Enter
   - Get your answer with sources!

## 📝 Example Queries

Here are some example questions to try:

- "What is the main topic of this document?"
- "Summarize the key points"
- "What are the important dates mentioned?"
- "Who are the main people discussed?"
- "What conclusions are drawn?"

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'streamlit'"
```bash
pip install -r requirements.txt
```

### "GROQ_API_KEY not found"
- Make sure `.env` file exists in project root
- Verify the key is correct in `.env`
- Restart the app: Press Ctrl+C and run `streamlit run app.py` again

### OCR not working
- Verify Tesseract is installed: `tesseract --version`
- On Windows, ensure it's in system PATH
- You can still use the app without OCR for digital PDFs

### "Connection error" or timeouts
- Check your internet connection
- Verify Groq API key is valid
- Check Groq service status at https://status.groq.com

## 🚀 Next Steps

### Local Testing
```bash
# Run tests
python test_app.py
```

### Deploy to Cloud
See [DEPLOYMENT.md](DEPLOYMENT.md) for:
- Streamlit Cloud
- Railway
- Render
- Docker
- And more...

## 💡 Tips

1. **Better Results**:
   - Use clear, specific questions
   - Upload documents that have good text extraction
   - For scanned PDFs, ensure good image quality

2. **Performance**:
   - Smaller PDFs process faster
   - Chat history helps with context
   - Clear session regularly for long sessions

3. **Customization**:
   - Edit model in `langgraph_rag.py` (line with `model_name=`)
   - Adjust chunk size in `pdf_processor.py`
   - Modify prompts in `langgraph_rag.py`

## 🆘 Need Help?

1. Check [README.md](README.md) for detailed info
2. Review [DEPLOYMENT.md](DEPLOYMENT.md) for deployment
3. Check Groq docs: https://console.groq.com/docs
4. Report issues on GitHub

## ✅ Checklist

- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] `.env` file with GROQ_API_KEY set
- [ ] Tesseract installed (optional)
- [ ] App runs without errors
- [ ] Successfully uploaded and queried a PDF

---

**Congrats!** You now have a working PDF AI Chatbot! 🎉

For production deployment, see [DEPLOYMENT.md](DEPLOYMENT.md)
