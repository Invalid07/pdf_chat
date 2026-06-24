"""
Test script for PDF AI Chatbot components
"""
import os
from dotenv import load_dotenv
from pdf_processor import PDFProcessor
from vector_store import VectorStore
from langgraph_rag import LangGraphRAG
from session_memory import SessionMemory

load_dotenv()

def test_session_memory():
    """Test session memory functionality."""
    print("Testing SessionMemory...")
    memory = SessionMemory("test_session")

    memory.add_message("user", "Hello, what is Python?")
    memory.add_file("test.pdf")
    memory.add_message("assistant", "Python is a programming language.")

    assert len(memory.get_chat_history()) == 2
    assert len(memory.uploaded_files) == 1
    assert "test.pdf" in memory.uploaded_files

    print("✅ SessionMemory tests passed!")

def test_vector_store():
    """Test vector store functionality."""
    print("\nTesting VectorStore...")
    vector_store = VectorStore()

    documents = [
        "Python is a high-level programming language.",
        "Machine learning is a subset of artificial intelligence.",
        "Vector databases are used for semantic search."
    ]

    metadata = [
        {"source": "doc1.pdf", "page": 1},
        {"source": "doc2.pdf", "page": 1},
        {"source": "doc3.pdf", "page": 2}
    ]

    vector_store.add_documents(documents, metadata)

    results = vector_store.retrieve("What is Python?", k=2)
    assert len(results) > 0
    assert "Python" in results[0][0] or any("Python" in r[0] for r in results)

    print("✅ VectorStore tests passed!")

def test_rag_pipeline():
    """Test RAG pipeline with vector store."""
    print("\nTesting LangGraphRAG...")

    vector_store = VectorStore()
    documents = [
        "Machine learning is a type of artificial intelligence that learns from data.",
        "Deep learning uses neural networks with multiple layers.",
        "Natural language processing helps computers understand human language."
    ]
    metadata = [
        {"source": "ml.pdf", "page": 1},
        {"source": "dl.pdf", "page": 2},
        {"source": "nlp.pdf", "page": 1}
    ]

    vector_store.add_documents(documents, metadata)

    rag = LangGraphRAG(vector_store)

    # Check if API key is set
    if not os.getenv("GROQ_API_KEY"):
        print("⚠️  GROQ_API_KEY not set. Skipping LLM tests.")
        print("   Please set GROQ_API_KEY in .env file")
        return

    result = rag.process_query("What is machine learning?")

    assert "answer" in result
    assert "sources" in result
    assert len(result["answer"]) > 0

    print("✅ LangGraphRAG tests passed!")
    print(f"   Answer: {result['answer'][:100]}...")

def run_all_tests():
    """Run all tests."""
    print("=" * 50)
    print("PDF AI Chatbot - Test Suite")
    print("=" * 50)

    try:
        test_session_memory()
        test_vector_store()
        test_rag_pipeline()

        print("\n" + "=" * 50)
        print("✅ All tests passed!")
        print("=" * 50)

    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")

if __name__ == "__main__":
    run_all_tests()
