from typing import List, Dict, Any
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langgraph.graph import StateGraph, END
from pydantic import BaseModel
import os

class RAGState(BaseModel):
    """State for RAG workflow."""
    question: str
    context: str = ""
    answer: str = ""
    sources: List[tuple] = []
    retrieved_chunks: List[str] = []
    error: str = ""

class LangGraphRAG:
    def __init__(self, vector_store=None):
        self.vector_store = vector_store
        self.llm = ChatGroq(
            api_key=os.getenv("GROQ_API_KEY"),
            model_name="mixtral-8x7b-32768",
            temperature=0.7,
            max_tokens=1024
        )
        self.graph = self._build_graph()

    def _build_graph(self):
        """Build the LangGraph workflow."""
        workflow = StateGraph(RAGState)

        workflow.add_node("retrieve", self._retrieve_documents)
        workflow.add_node("generate", self._generate_answer)
        workflow.add_node("format_response", self._format_response)

        workflow.set_entry_point("retrieve")
        workflow.add_edge("retrieve", "generate")
        workflow.add_edge("generate", "format_response")
        workflow.add_edge("format_response", END)

        return workflow.compile()

    def _retrieve_documents(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Retrieve relevant documents from vector store."""
        question = state.get("question", "")

        if not self.vector_store or len(self.vector_store.chunks) == 0:
            state["error"] = "No documents uploaded yet."
            state["context"] = ""
            return state

        retrieved = self.vector_store.retrieve(question, k=5)

        if not retrieved:
            state["error"] = "Could not find relevant information."
            state["context"] = ""
            return state

        # Extract context and metadata
        chunks = [chunk[0] for chunk in retrieved]
        sources = list(set([(chunk[1].get("source", "Unknown"), chunk[1].get("page", 0)) for chunk in retrieved]))

        state["context"] = "\n\n".join(chunks)
        state["retrieved_chunks"] = chunks
        state["sources"] = sources

        return state

    def _generate_answer(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Generate answer using LLM."""
        if state.get("error"):
            state["answer"] = state["error"]
            return state

        question = state.get("question", "")
        context = state.get("context", "")

        prompt = PromptTemplate(
            input_variables=["context", "question"],
            template="""You are a helpful AI assistant. Answer the question based on the provided context.
If the answer is not in the context, say "I don't have information about this in the documents."

Context:
{context}

Question: {question}

Answer:"""
        )

        formatted_prompt = prompt.format(context=context, question=question)
        response = self.llm.invoke(formatted_prompt)
        state["answer"] = response.content

        return state

    def _format_response(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Format the final response."""
        return state

    def process_query(self, question: str) -> Dict[str, Any]:
        """Process a user query through the RAG pipeline."""
        initial_state = {
            "question": question,
            "context": "",
            "answer": "",
            "sources": [],
            "retrieved_chunks": [],
            "error": ""
        }

        result = self.graph.invoke(initial_state)

        return {
            "answer": result.get("answer", ""),
            "sources": result.get("sources", []),
            "relevant_chunks": result.get("retrieved_chunks", [])[:3],
            "error": result.get("error", "")
        }
