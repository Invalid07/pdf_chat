import streamlit as st
import os
import tempfile
from dotenv import load_dotenv

from pdf_processor import PDFProcessor
from vector_store import VectorStore
from langgraph_rag import LangGraphRAG
from session_memory import SessionMemory

load_dotenv()

st.set_page_config(page_title="PDF AI Chatbot", layout="wide")

# Initialize session state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = VectorStore()
if "rag_pipeline" not in st.session_state:
    st.session_state.rag_pipeline = LangGraphRAG(st.session_state.vector_store)
if "session_memory" not in st.session_state:
    st.session_state.session_memory = SessionMemory()
if "pdf_processor" not in st.session_state:
    st.session_state.pdf_processor = PDFProcessor()
if "uploaded_pdfs" not in st.session_state:
    st.session_state.uploaded_pdfs = []

st.title("📄 PDF AI Chatbot")
st.markdown("Upload PDFs and ask questions about their content using AI-powered retrieval.")

# Sidebar for PDF upload
with st.sidebar:
    st.header("📤 Document Management")

    uploaded_files = st.file_uploader(
        "Upload PDF files (max 50MB)",
        type="pdf",
        accept_multiple_files=True
    )

    if uploaded_files:
        if st.button("Process PDFs", use_container_width=True):
            progress_bar = st.progress(0)
            status_text = st.empty()

            for idx, uploaded_file in enumerate(uploaded_files):
                status_text.text(f"Processing: {uploaded_file.name}")

                # Save to temp file
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                    tmp_file.write(uploaded_file.read())
                    tmp_path = tmp_file.name

                try:
                    # Extract text and chunks
                    full_text, chunks = st.session_state.pdf_processor.extract_text_from_pdf(tmp_path)

                    # Add to vector store
                    chunk_texts = [chunk["text"] for chunk in chunks]
                    st.session_state.vector_store.add_documents(chunk_texts, chunks)

                    # Add to session memory
                    st.session_state.session_memory.add_file(uploaded_file.name)

                    st.session_state.uploaded_pdfs.append(uploaded_file.name)

                    progress_bar.progress((idx + 1) / len(uploaded_files))

                except Exception as e:
                    st.error(f"Error processing {uploaded_file.name}: {str(e)}")
                finally:
                    os.unlink(tmp_path)

            status_text.success("✅ All PDFs processed successfully!")
            st.session_state.session_memory.save_session()

    if st.session_state.uploaded_pdfs:
        st.subheader("Uploaded Documents")
        for pdf in st.session_state.uploaded_pdfs:
            st.text(f"✓ {pdf}")

        if st.button("Clear All Documents", use_container_width=True):
            st.session_state.vector_store.clear()
            st.session_state.uploaded_pdfs = []
            st.session_state.session_memory.clear_session()
            st.rerun()

# Main chat interface
st.subheader("💬 Chat with Your Documents")

# Display chat history
chat_container = st.container()
with chat_container:
    for message in st.session_state.session_memory.get_chat_history():
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            # Show sources if available
            if message.get("metadata", {}).get("sources"):
                with st.expander("📚 Sources"):
                    for source, page in message["metadata"]["sources"]:
                        st.text(f"📄 {source} (Page {page})")

# Chat input
if st.session_state.uploaded_pdfs:
    user_input = st.chat_input("Ask a question about your documents...")

    if user_input:
        # Add user message to memory
        st.session_state.session_memory.add_message("user", user_input)

        # Display user message
        with st.chat_message("user"):
            st.markdown(user_input)

        # Generate response
        with st.chat_message("assistant"):
            response_placeholder = st.empty()

            result = st.session_state.rag_pipeline.process_query(user_input)

            # Display answer
            response_placeholder.markdown(result["answer"])

            # Display sources
            if result["sources"]:
                with st.expander("📚 Sources"):
                    for source, page in result["sources"]:
                        st.text(f"📄 {source} (Page {page})")

            # Display relevant chunks
            if result["relevant_chunks"]:
                with st.expander("🔍 Relevant Excerpts"):
                    for chunk in result["relevant_chunks"]:
                        st.text(chunk[:300] + "..." if len(chunk) > 300 else chunk)

        # Add assistant message to memory with sources
        st.session_state.session_memory.add_message(
            "assistant",
            result["answer"],
            metadata={"sources": result["sources"]}
        )
        st.session_state.session_memory.save_session()

else:
    st.info("👆 Upload a PDF to get started!")

# Footer
st.divider()
st.markdown("---")
st.markdown(
    """
    **Features:**
    - 📄 PDF upload and processing (up to 50MB)
    - 🤖 AI-powered Q&A using Groq API
    - 🔍 Document retrieval and citation
    - 💾 Session memory persistence
    - 📖 OCR support for scanned PDFs
    """
)
