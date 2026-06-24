# 📁 Project Structure

```
test/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── .gitignore                      # Git ignore rules
│
├── Core Modules
│   ├── pdf_processor.py           # PDF text extraction + OCR
│   ├── vector_store.py            # FAISS vector database
│   ├── rag_pipeline.py            # Basic RAG pipeline
│   ├── langgraph_rag.py           # LangGraph orchestration
│   └── session_memory.py          # Session state management
│
├── Configuration
│   ├── .streamlit/
│   │   └── config.toml            # Streamlit settings
│   ├── Dockerfile                 # Docker container config
│   ├── docker-compose.yml         # Docker Compose orchestration
│   ├── setup.bat                  # Windows setup script
│   └── setup.sh                   # Unix/Linux setup script
│
├── Documentation
│   ├── README.md                  # Main documentation
│   ├── QUICKSTART.md              # 5-minute quick start guide
│   ├── DEPLOYMENT.md              # Deployment instructions
│   └── PROJECT_STRUCTURE.md       # This file
│
└── Testing
    └── test_app.py                # Unit tests
```

## 🔄 Data Flow

```
User Input (PDF/Question)
    ↓
Streamlit UI (app.py)
    ├─→ PDF Upload → PDFProcessor → Text Extraction + OCR
    │                                     ↓
    │                          VectorStore (FAISS)
    │                                     ↓
    │                        Chunks + Embeddings stored
    │
    └─→ User Question → LangGraphRAG
                             ├─→ Retrieve (VectorStore)
                             ├─→ Generate (Groq LLM)
                             └─→ Format Response
                                     ↓
                             Display Answer + Sources
                                     ↓
                        SessionMemory (Chat History)
```

## 📦 Module Descriptions

### `app.py`
Main Streamlit application that ties everything together.

**Key Features**:
- PDF upload and processing
- Chat interface
- Session state management
- Response display with sources

**Streamlit Concepts Used**:
- `st.session_state` for persistent variables
- `st.file_uploader` for PDF input
- `st.chat_message` for chat UI
- `st.expander` for collapsible sections

### `pdf_processor.py`
Handles PDF processing with OCR support.

**Methods**:
- `extract_text_from_pdf()` - Extract text and detect scanned pages
- `_ocr_page()` - Apply Tesseract OCR to images
- `chunk_text()` - Split text into overlapping chunks

**Dependencies**:
- `fitz` (PyMuPDF) - PDF reading
- `pytesseract` - OCR
- `PIL` - Image processing

### `vector_store.py`
Vector database for document retrieval.

**Methods**:
- `add_documents()` - Add text chunks with embeddings
- `retrieve()` - Semantic search using FAISS
- `clear()` - Reset the index

**Architecture**:
- Embedding Model: HuggingFace `all-MiniLM-L6-v2`
- Index Type: FAISS FlatL2 (exact search)
- Distance Metric: Euclidean distance

### `langgraph_rag.py`
LangGraph-based RAG workflow orchestration.

**Workflow Nodes**:
1. `retrieve` - Fetch relevant documents
2. `generate` - Create response with LLM
3. `format_response` - Format final output

**State Machine**:
```
retrieve → generate → format_response → END
```

### `rag_pipeline.py`
Fallback basic RAG implementation (not used by default).

### `session_memory.py`
Session persistence and chat history management.

**Methods**:
- `add_message()` - Log user/assistant messages
- `add_file()` - Track uploaded files
- `save_session()` - Persist to JSON
- `load_session()` - Restore from JSON
- `get_chat_history()` - Retrieve conversation

## 🔧 Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **UI** | Streamlit | Web interface |
| **Processing** | PyMuPDF | PDF handling |
| **OCR** | Tesseract | Scanned document text |
| **Embeddings** | HuggingFace | Document embeddings |
| **Vector DB** | FAISS | Semantic search |
| **LLM** | Groq API | Answer generation |
| **Orchestration** | LangGraph | Workflow management |
| **Async** | Python async | Concurrent operations |
| **Storage** | JSON | Session persistence |

## 📊 Configuration Files

### `.env`
```
GROQ_API_KEY=your_api_key_here
```

### `.streamlit/config.toml`
Streamlit app configuration:
- Theme colors
- UI layout settings
- Upload size limits
- Security settings

### `requirements.txt`
Python package versions. Key packages:
- `streamlit` - Web framework
- `langchain` + `langchain-groq` - LLM integration
- `langgraph` - Workflow orchestration
- `pymupdf` - PDF processing
- `pytesseract` - OCR
- `faiss-cpu` - Vector database

## 🔐 Security Considerations

1. **API Keys**: Never commit `.env` file
2. **Input Validation**: File size limits enforced
3. **Session Isolation**: Each session has separate state
4. **HTTPS**: Recommended for deployment
5. **Rate Limiting**: Implement on production servers

## 📈 Performance Optimization

### Vector Store
- Chunk size: 500 characters
- Chunk overlap: 50 characters
- Retrieval k: 5 (top-5 documents)
- Embedding model: Lightweight (82MB)

### LLM
- Model: Mixtral 8x7B (fast)
- Temperature: 0.7 (balanced)
- Max tokens: 1024
- Stream capable

### Caching
- Streamlit auto-caches functions
- File uploads cached
- Vector embeddings cached

## 🧪 Testing

Run tests with:
```bash
python test_app.py
```

Tests cover:
- Session memory CRUD
- Vector store retrieval
- RAG pipeline with mock data
- LLM integration (optional)

## 🚀 Deployment

### Development
```bash
streamlit run app.py --logger.level=debug
```

### Production
```bash
streamlit run app.py --logger.level=info
docker-compose up --prod
```

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed guides.

## 📝 Adding Features

### Add a New LLM Model

Edit `langgraph_rag.py`:
```python
self.llm = ChatGroq(
    model_name="gemma-7b-it"  # Change this
)
```

### Customize Prompts

Edit `langgraph_rag.py` `_generate_answer()` method:
```python
prompt = PromptTemplate(
    template="Your custom prompt here..."
)
```

### Change Embedding Model

Edit `vector_store.py`:
```python
self.embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
```

### Modify Vector Store Size

Edit `pdf_processor.py`:
```python
def chunk_text(self, text: str, chunk_size: int = 1000, overlap: int = 100):
```

## 🔗 Dependencies Map

```
app.py
├─ pdf_processor.py
│  ├─ fitz
│  ├─ pytesseract
│  └─ PIL
├─ vector_store.py
│  ├─ faiss
│  ├─ langchain
│  └─ numpy
├─ langgraph_rag.py
│  ├─ langchain_groq
│  ├─ langgraph
│  └─ pydantic
└─ session_memory.py
   ├─ datetime
   ├─ json
   └─ os
```

## 📚 External Resources

- [Streamlit Docs](https://docs.streamlit.io)
- [LangChain Docs](https://python.langchain.com)
- [LangGraph Docs](https://langchain-ai.github.io/langgraph)
- [Groq API Docs](https://console.groq.com/docs)
- [FAISS GitHub](https://github.com/facebookresearch/faiss)

---

Last updated: 2026-06-23
