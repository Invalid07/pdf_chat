from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from typing import List, Dict
import os

class RAGPipeline:
    def __init__(self, vector_store=None):
        self.vector_store = vector_store
        self.llm = ChatGroq(
            api_key=os.getenv("GROQ_API_KEY"),
            model_name="mixtral-8x7b-32768",
            temperature=0.7,
            max_tokens=1024
        )

        self.qa_prompt = PromptTemplate(
            input_variables=["context", "question"],
            template="""You are a helpful AI assistant. Answer the question based on the provided context.
If the answer is not in the context, say "I don't have information about this in the documents."

Context:
{context}

Question: {question}

Answer:"""
        )

    def retrieve_and_answer(self, question: str, k: int = 5) -> Dict[str, any]:
        """Retrieve relevant documents and generate answer."""
        if not self.vector_store or len(self.vector_store.chunks) == 0:
            return {
                "answer": "No documents uploaded yet. Please upload a PDF first.",
                "sources": [],
                "relevant_chunks": []
            }

        # Retrieve relevant chunks
        retrieved = self.vector_store.retrieve(question, k=k)

        if not retrieved:
            return {
                "answer": "Could not find relevant information in the documents.",
                "sources": [],
                "relevant_chunks": []
            }

        # Format context
        context = "\n\n".join([chunk[0] for chunk in retrieved])

        # Generate answer
        chain = LLMChain(llm=self.llm, prompt=self.qa_prompt)
        answer = chain.run(context=context, question=question)

        # Extract sources
        sources = list(set([(chunk[1].get("source", "Unknown"), chunk[1].get("page", 0)) for chunk in retrieved]))

        return {
            "answer": answer,
            "sources": sources,
            "relevant_chunks": [chunk[0][:200] + "..." for chunk in retrieved]
        }

    def stream_answer(self, question: str, k: int = 5):
        """Stream the answer for real-time display."""
        if not self.vector_store or len(self.vector_store.chunks) == 0:
            yield "No documents uploaded yet. Please upload a PDF first."
            return

        retrieved = self.vector_store.retrieve(question, k=k)

        if not retrieved:
            yield "Could not find relevant information in the documents."
            return

        context = "\n\n".join([chunk[0] for chunk in retrieved])

        chain = LLMChain(llm=self.llm, prompt=self.qa_prompt)

        # Stream response
        for token in self.llm.stream(self.qa_prompt.format(context=context, question=question)):
            yield token.content if hasattr(token, 'content') else token
