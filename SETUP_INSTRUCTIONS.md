# 🔧 Complete Setup Instructions

This document provides detailed setup instructions for the PDF AI Chatbot.

## ✅ System Requirements

- **Python**: 3.9 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Storage**: 500MB for dependencies
- **OS**: Windows, macOS, or Linux

## 🚀 Installation Steps

### Step 1: Prepare Your Environment

#### On Windows:
1. Open Command Prompt or PowerShell
2. Navigate to your project directory
3. Run setup script: `setup.bat`

#### On macOS/Linux:
1. Open Terminal
2. Navigate to your project directory
3. Run setup script:
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

#### Manual Setup (All Platforms):

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Install Tesseract OCR (Optional but Recommended)

For scanned PDF support, install Tesseract:

#### Windows:
1. Download installer: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer (e.g., `tesseract-ocr-w64-setup-v5.3.0.exe`)
3. Accept default installation path: `C:\Program Files\Tesseract-OCR`
4. Note: You may need to add it to PATH or configure it in code

#### macOS:
```bash
# Using Homebrew (recommended)
brew install tesseract

# Or with MacPorts:
sudo port install tesseract
```

#### Linux (Ubuntu/Debian):
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

#### Linux (CentOS/RHEL):
```bash
sudo yum install tesseract
```

**Verify Installation**:
```bash
tesseract --version
```

### Step 3: Configure Groq API Key

1. **Get Your API Key**:
   - Visit https://console.groq.com
   - Click "API Keys" in the menu
   - Click "Create New API Key"
   - Copy the generated key

2. **Set Environment Variable**:

   Option A: Using .env file (Recommended)
   ```bash
   # Create .env file from template
   cp .env.example .env
   
   # Edit the file and add your key
   # Windows (Notepad):
   notepad .env
   
   # macOS/Linux (Nano):
   nano .env
   ```

   Add this line:
   ```
   GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxx
   ```

   Option B: Set environment variable directly
   ```bash
   # Windows (PowerShell):
   $env:GROQ_API_KEY = "your_key_here"
   
   # Windows (CMD):
   set GROQ_API_KEY=your_key_here
   
   # macOS/Linux:
   export GROQ_API_KEY=your_key_here
   ```

### Step 4: Verify Installation

```bash
# Activate virtual environment (if not active)
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Test imports
python -c "import streamlit; import langchain; import faiss; print('✅ All imports successful')"

# Run tests
python test_app.py
```

Expected output:
```
✅ SessionMemory tests passed!
✅ VectorStore tests passed!
✅ LangGraphRAG tests passed!
✅ All tests passed!
```

## 🎯 Running the Application

### Local Development:

```bash
# Activate virtual environment
source venv/bin/activate  # Windows: venv\Scripts\activate

# Run the app
streamlit run app.py
```

Access the app at: `http://localhost:8501`

### With Custom Port:

```bash
streamlit run app.py --server.port 8502
```

### Debug Mode:

```bash
streamlit run app.py --logger.level=debug
```

## 🐳 Docker Setup

### Build and Run with Docker:

```bash
# Build image
docker build -t pdf-chatbot .

# Run container
docker run -p 8501:8501 -e GROQ_API_KEY="your_key_here" pdf-chatbot
```

### Using Docker Compose:

```bash
# Create .env file with your key
echo "GROQ_API_KEY=your_key_here" > .env

# Start services
docker-compose up

# Stop services
docker-compose down

# View logs
docker-compose logs -f
```

## 📝 First Run Checklist

- [ ] Python 3.9+ installed
- [ ] Virtual environment created and activated
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Groq API key obtained from console.groq.com
- [ ] `.env` file created with GROQ_API_KEY
- [ ] Tests pass: `python test_app.py`
- [ ] App runs: `streamlit run app.py`
- [ ] Accessible at `http://localhost:8501`

## 🆘 Troubleshooting

### Module Not Found Errors

**Problem**: `ModuleNotFoundError: No module named 'streamlit'`

**Solution**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Windows: venv\Scripts\activate

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

### GROQ_API_KEY Not Found

**Problem**: `Error: GROQ_API_KEY environment variable not set`

**Solution**:
1. Verify `.env` file exists in project root
2. Check file contains: `GROQ_API_KEY=your_actual_key`
3. Restart the application after adding key
4. Try setting environment variable directly:
   ```bash
   export GROQ_API_KEY="your_key_here"
   streamlit run app.py
   ```

### Tesseract Not Found

**Problem**: `TesseractNotFoundError: tesseract is not installed or it's not in your PATH`

**Solution**:

Option 1: Install Tesseract (see Step 2 above)

Option 2: Configure path in code (temporary workaround):
```python
# In pdf_processor.py, add at the top:
import pytesseract
pytesseract.pytesseract.pytesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'  # Windows
# or
pytesseract.pytesseract.pytesseract_cmd = '/usr/local/bin/tesseract'  # macOS
```

Option 3: App works without OCR for digital PDFs - skip this step

### Port Already in Use

**Problem**: `Address already in use (port 8501)`

**Solution**:
```bash
# Use different port
streamlit run app.py --server.port 8502

# Or kill process using port 8501
# Windows (PowerShell):
Get-Process | Where-Object {$_.Id -eq (Get-NetTCPConnection -LocalPort 8501 -ErrorAction SilentlyContinue).OwningProcess}

# macOS/Linux:
lsof -ti:8501 | xargs kill -9
```

### Memory Issues

**Problem**: Application crashes or runs slowly

**Solution**:
1. Reduce chunk size in `pdf_processor.py`:
   ```python
   chunk_size = 300  # Was 500
   ```

2. Reduce retrieval k in `langgraph_rag.py`:
   ```python
   retrieved = self.vector_store.retrieve(question, k=3)  # Was 5
   ```

3. Use lighter embedding model in `vector_store.py`:
   ```python
   self.embeddings = HuggingFaceEmbeddings(
       model_name="distiluse-base-multilingual-cased-v2"  # Smaller model
   )
   ```

### FAISS Index Errors

**Problem**: `RuntimeError: Error in _initialize_index_`

**Solution**:
1. Clear session files:
   ```bash
   rm session_*.json
   ```

2. Clear chat history in app and re-upload PDFs

3. Restart application

## 🔄 Updating Dependencies

```bash
# Update all packages
pip install --upgrade -r requirements.txt

# Show outdated packages
pip list --outdated

# Update specific package
pip install --upgrade streamlit
```

## 🧹 Cleanup

Remove unnecessary files:
```bash
# Remove session files
rm session_*.json

# Remove Python cache
find . -type d -name __pycache__ -exec rm -r {} +

# Remove virtual environment
rm -rf venv  # On Windows: rmdir /s venv
```

## 🔐 Security Notes

1. **Never commit .env file** - it's in .gitignore
2. **Don't share your API key** - keep it secret
3. **Regenerate key** if accidentally exposed
4. **Use environment variables** in production
5. **Enable HTTPS** for cloud deployment

## 📊 Performance Tips

1. **Startup Time**:
   - First run takes longer (downloads embedding model)
   - Subsequent runs are faster due to caching

2. **Query Performance**:
   - Smaller PDFs (< 50 pages) process faster
   - Specific questions get better results
   - More specific chunks improve relevance

3. **Memory Usage**:
   - Each PDF chunk stored in memory
   - FAISS index fits in RAM for most use cases
   - Clear session regularly for long sessions

## 🎓 Next Steps

1. **Learn the Codebase**:
   - Read [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
   - Review [README.md](README.md)

2. **Customize**:
   - Change LLM model in `langgraph_rag.py`
   - Modify prompts for different use cases
   - Adjust UI in `app.py`

3. **Deploy**:
   - See [DEPLOYMENT.md](DEPLOYMENT.md)
   - Deploy to Streamlit Cloud, Railway, or Docker

4. **Extend**:
   - Add support for other document types
   - Implement database persistence
   - Add user authentication

## 📞 Getting Help

- **Streamlit Issues**: https://github.com/streamlit/streamlit/issues
- **Groq API Help**: https://console.groq.com/docs
- **LangChain Docs**: https://python.langchain.com/docs
- **General Python Help**: https://stackoverflow.com

---

**Congratulations!** You're now ready to use the PDF AI Chatbot! 🎉

Start with [QUICKSTART.md](QUICKSTART.md) for a 5-minute walkthrough.
