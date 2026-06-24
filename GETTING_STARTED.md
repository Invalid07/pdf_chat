# 🎯 Getting Started Guide

Welcome! This is your starting point. Read this first, then follow the links to detailed guides.

## 📍 Where Are You?

Choose your path:

### 👤 "I just downloaded this and don't know where to start"
→ Start here! Follow the steps below.

### 👨‍💻 "I'm a developer and want to understand the code"
→ Read [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

### 🚀 "I want to deploy this to the cloud"
→ Read [DEPLOYMENT.md](DEPLOYMENT.md)

### 🔧 "I'm having setup issues"
→ Read [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md) - Troubleshooting section

### ⚡ "I want a quick 5-minute walkthrough"
→ Read [QUICKSTART.md](QUICKSTART.md)

---

## 🚀 30-Second Startup Guide

### For the Impatient:

```bash
# Windows
setup.bat
# Then edit .env with your Groq API key from https://console.groq.com
streamlit run app.py

# macOS/Linux
chmod +x setup.sh
./setup.sh
# Then edit .env with your Groq API key from https://console.groq.com
streamlit run app.py
```

Done! Open `http://localhost:8501` 🎉

---

## 📋 Complete Setup Checklist

Follow these steps in order:

### ✅ Phase 1: System Setup (10 minutes)

- [ ] You have Python 3.9+ installed
  - Check: `python --version` in terminal
  - Install from: https://www.python.org/downloads/

- [ ] You can run scripts
  - Windows: Command Prompt or PowerShell available
  - macOS/Linux: Terminal available

- [ ] You have ~500MB free disk space

### ✅ Phase 2: Project Setup (5 minutes)

- [ ] Navigate to project directory
  ```bash
  cd Downloads/test
  ```

- [ ] Run setup script
  - Windows: `setup.bat`
  - macOS/Linux: `chmod +x setup.sh && ./setup.sh`

- [ ] Verify installation
  ```bash
  python test_app.py
  ```

### ✅ Phase 3: API Configuration (2 minutes)

- [ ] Get Groq API key
  1. Visit: https://console.groq.com
  2. Login or create account (free)
  3. Go to "API Keys"
  4. Click "Create New API Key"
  5. Copy the key (starts with `gsk_`)

- [ ] Configure API key
  ```bash
  # Edit .env file
  # Windows: notepad .env
  # macOS/Linux: nano .env
  
  # Add this line:
  GROQ_API_KEY=your_key_here
  ```

### ✅ Phase 4: Launch (1 minute)

- [ ] Activate virtual environment (if not already)
  ```bash
  # Windows:
  venv\Scripts\activate
  
  # macOS/Linux:
  source venv/bin/activate
  ```

- [ ] Start the app
  ```bash
  streamlit run app.py
  ```

- [ ] Open browser to `http://localhost:8501`

### ✅ Phase 5: Test (2 minutes)

- [ ] Upload a PDF
  - Click "Upload PDF files" sidebar
  - Select any PDF from your computer
  - Click "Process PDFs"
  - Wait for "✅ All PDFs processed successfully!"

- [ ] Ask a question
  - Type in chat box: "What is this document about?"
  - Press Enter
  - See AI response with sources

## 🎓 Understanding the Project

```
Your Project Structure:
┌─ App Files (code that runs)
│  ├─ app.py                 (the web interface)
│  ├─ pdf_processor.py       (handles PDFs)
│  ├─ vector_store.py        (search database)
│  ├─ langgraph_rag.py       (AI brain)
│  └─ session_memory.py      (remembers chat)
│
├─ Config Files
│  ├─ .env                   (your API key goes here)
│  ├─ requirements.txt       (dependencies to install)
│  └─ Dockerfile             (for cloud deployment)
│
└─ Documentation
   ├─ QUICKSTART.md          (5-min guide)
   ├─ SETUP_INSTRUCTIONS.md  (detailed setup)
   ├─ DEPLOYMENT.md          (how to share online)
   ├─ README.md              (full manual)
   └─ PROJECT_STRUCTURE.md   (code walkthrough)
```

## 🆘 Common Issues & Quick Fixes

### "ModuleNotFoundError"
```bash
# Make sure environment is activated
source venv/bin/activate  # or venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

### "GROQ_API_KEY not found"
1. Check .env file exists
2. Check it has your actual key (not the example)
3. Restart the app after saving .env

### "Port 8501 already in use"
```bash
# Use a different port
streamlit run app.py --server.port 8502
```

### "Can't find Tesseract"
- **For digital PDFs**: Don't worry, app works fine without it
- **For scanned PDFs**: Install Tesseract (see SETUP_INSTRUCTIONS.md)

**More issues?** See [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md) Troubleshooting section.

## 🎯 What You Can Do After Setup

### Immediately
1. Upload a PDF ✅
2. Ask questions about it ✅
3. See AI answers with sources ✅
4. Save chat history ✅

### Within 1 Hour
1. Customize the UI
2. Change the AI model
3. Adjust prompt instructions
4. Try different PDFs

### Within 1 Day
1. Deploy to Streamlit Cloud (free, shareable link)
2. Add more features
3. Customize styling

### Within 1 Week
1. Deploy privately
2. Add user authentication
3. Integrate with other tools
4. Scale to production

## 📚 Documentation Roadmap

Read in this order:

1. **GETTING_STARTED.md** ← You are here
2. **QUICKSTART.md** (5-min walkthrough)
3. **README.md** (full documentation)
4. **SETUP_INSTRUCTIONS.md** (if you have issues)
5. **PROJECT_STRUCTURE.md** (to understand code)
6. **DEPLOYMENT.md** (to go live)

## 🔐 Important Security Notes

⚠️ **NEVER:**
- Commit `.env` file to Git
- Share your Groq API key
- Post key in public places

✅ **ALWAYS:**
- Keep `.env` in `.gitignore`
- Regenerate key if exposed
- Use environment variables

## 💬 Key Concepts Explained

### What is RAG?
**Retrieval Augmented Generation** - Finding relevant documents first, then using them to answer questions. Like asking someone to read a book before answering questions about it.

### What is FAISS?
**Vector database** - Stores document chunks as numbers (embeddings) so the AI can quickly find relevant information.

### What is LangGraph?
**Workflow tool** - Helps organize AI operations (retrieve → generate → format) in a clear, testable way.

### What is Groq?
**Fast AI service** - Provides the AI model (Mixtral) that actually answers your questions.

### What is Streamlit?
**Web framework** - Turns Python code into an interactive web app without needing JavaScript.

## 🚀 Ready?

Follow the setup checklist above, then:

1. Run `streamlit run app.py`
2. Upload a PDF
3. Ask a question
4. See it work! 🎉

## 📞 Still Stuck?

1. Check [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md) - Troubleshooting
2. Check [README.md](README.md) - Full documentation  
3. Check error messages - they usually tell you what's wrong
4. Google the error message + "python" - often has solutions

## ✨ Next Steps

- [ ] **Right now:** Complete setup checklist above
- [ ] **In 5 min:** Have app running locally
- [ ] **In 1 hour:** Deploy to cloud (optional)
- [ ] **In 1 day:** Customize for your needs

---

## 📊 Quick Reference

| What | How | Where |
|------|-----|-------|
| Setup help | Run setup script | setup.bat / setup.sh |
| Get API key | Visit console.groq.com | Free tier available |
| Run app | `streamlit run app.py` | http://localhost:8501 |
| Understand code | Read PROJECT_STRUCTURE.md | In this folder |
| Deploy online | Follow DEPLOYMENT.md | In this folder |
| Troubleshoot | Check SETUP_INSTRUCTIONS.md | In this folder |

---

**You've got this!** 💪

All files are ready, setup is automated, and documentation is comprehensive.

**Next action:** Run setup script and get your Groq API key.

Good luck! 🚀
