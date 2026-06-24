# 📄 PDF AI Chatbot

An intelligent web application that allows users to upload PDF documents and ask questions about their contents using LLM-powered retrieval augmented generation (RAG).

## ✨ Features

### Core Features
- **PDF Upload**: Support for files up to 50MB
- **Text Extraction**: Automatic text extraction from PDFs
- **OCR Support**: Automatic OCR for scanned PDFs and images
- **Document Search & Retrieval**: FAISS-based vector database for semantic search
- **AI-Powered Q&A**: Real-time responses using Groq API
- **Source Attribution**: Track and display source pages for answers
- **Chat History**: Persistent session memory across conversations
- **Multiple PDF Support**: Process and query multiple documents simultaneously

### Bonus Features
- Streaming responses for real-time feedback
- Session memory persistence
- Docker deployment support
- Citation tracking with page numbers

## 🏗️ Architecture

```
┌─────────────────┐
│  Streamlit UI   │
└────────┬────────┘
         │
    ┌────▼────────────┐
    │  Session Memory │
    └────────────────┘
         │
    ┌────▼───────────────┐
    │  PDF Processor     │
    │  (Text + OCR)      │
    └────────┬───────────┘
             │
    ┌────────▼───────────┐
    │  Vector Store      │
    │  (FAISS + HF)      │
    └────────┬───────────┘
             │
    ┌────────▼───────────┐
    │  RAG Pipeline      │
    │  (Groq + Prompts)  │
    └────────────────────┘
```

## 📋 Requirements

- Python 3.9+
- Groq API Key ([Get one here](https://console.groq.com))
- Tesseract OCR (for scanned PDFs)

## 🚀 Quick Start

### Local Setup

1. **Clone and install dependencies**:
   ```bash
   cd test
   pip install -r requirements.txt
   ```

2. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env and add your GROQ_API_KEY
   ```

3. **Install Tesseract OCR** (if needed for scanned PDFs):
   - **Windows**: Download from https://github.com/UB-Mannheim/tesseract/wiki
   - **macOS**: `brew install tesseract`
   - **Linux**: `sudo apt-get install tesseract-ocr`

4. **Run the app**:
   ```bash
   streamlit run app.py
   ```

   The app will be available at `http://localhost:8501`

### Docker Deployment

1. **Build and run with Docker Compose**:
   ```bash
   docker-compose up --build
   ```

2. **Access the app**:
   - Local: `http://localhost:8501`

## 📦 Project Structure

```
test/
├── app.py                 # Main Streamlit application
├── pdf_processor.py      # PDF text extraction & OCR
├── vector_store.py       # FAISS-based document store
├── rag_pipeline.py       # RAG orchestration with Groq
├── session_memory.py     # Session state management
├── requirements.txt      # Python dependencies
├── Dockerfile           # Docker configuration
├── docker-compose.yml   # Docker Compose setup
├── .env.example         # Environment template
└── README.md           # This file
```

## 🔧 Configuration

### Environment Variables

```env
GROQ_API_KEY=your_api_key_here
```

### Customization

**Vector Store Parameters** (vector_store.py):
- `chunk_size`: 500 (characters per chunk)
- `overlap`: 50 (overlapping characters)
- `k`: 5 (number of retrieved documents)

**LLM Parameters** (rag_pipeline.py):
- `model_name`: "mixtral-8x7b-32768"
- `temperature`: 0.7
- `max_tokens`: 1024

## 💡 How It Works

1. **Upload**: User uploads PDF(s)
2. **Process**: PDFProcessor extracts text and applies OCR if needed
3. **Chunk**: Text is split into overlapping chunks
4. **Embed**: Chunks are embedded using HuggingFace embeddings
5. **Store**: Embeddings are stored in FAISS vector database
6. **Query**: User asks a question
7. **Retrieve**: FAISS retrieves top-K similar chunks
8. **Generate**: Groq LLM generates answer with context
9. **Display**: Answer with sources and citations shown to user

## 🔐 Security

- ⚠️ **Never commit your .env file** with real API keys
- Use `.env.example` as a template
- API keys are loaded from environment variables only
- Session data is stored locally and not shared

## 📱 Deployment Options

### Streamlit Cloud

1. Push code to GitHub
2. Visit https://streamlit.io/cloud
3. Connect your GitHub repo
4. Add secrets (GROQ_API_KEY) in the app settings
5. Deploy!

### Heroku (with Docker)

```bash
heroku login
heroku create your-app-name
heroku config:set GROQ_API_KEY=your_key
git push heroku main
```

### Railway / Render

Follow similar steps - set environment variables and push code.

## 🐛 Troubleshooting

### "Module not found" errors
```bash
pip install -r requirements.txt
```

### OCR not working
- Ensure Tesseract is installed
- On Windows, set path in environment variables
- For Docker, Tesseract is pre-installed

### Groq API errors
- Verify your API key is correct
- Check rate limits at https://console.groq.com
- Ensure you have API credits

### FAISS index errors
- Clear session and re-upload PDFs
- Check available disk space

## 📚 Tech Stack

- **Frontend**: Streamlit
- **Embeddings**: HuggingFace (all-MiniLM-L6-v2)
- **Vector DB**: FAISS
- **LLM**: Groq (Mixtral 8x7B)
- **PDF Processing**: PyMuPDF + Tesseract
- **Backend**: Python 3.11+

## 🎯 API Models Available

### Groq Models
- `mixtral-8x7b-32768` (Default, faster)
- `llama-2-70b-chat`
- `gemma-7b-it`

## 📝 License

MIT

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Groq API documentation
3. Check LangChain documentation

## 🚀 Future Enhancements

- [ ] Web UI improvements
- [ ] Support for more document formats (DOCX, PPTX)
- [ ] Advanced filtering options
- [ ] Multi-user sessions with authentication
- [ ] Real-time streaming responses
- [ ] Citation highlighting in PDFs
- [ ] Export chat history as PDF

---

Built with ❤️ using Streamlit, LangChain, and Groq API
