import faiss
import numpy as np
from langchain.embeddings import HuggingFaceEmbeddings
from typing import List, Tuple

class VectorStore:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.index = None
        self.chunks = []
        self.chunk_metadata = []

    def add_documents(self, chunks: List[str], metadata: List[dict] = None):
        """Add document chunks to vector store."""
        embeddings = self.embeddings.embed_documents(chunks)
        embeddings_array = np.array(embeddings).astype('float32')

        if self.index is None:
            dimension = embeddings_array.shape[1]
            self.index = faiss.IndexFlatL2(dimension)

        self.index.add(embeddings_array)
        self.chunks.extend(chunks)

        if metadata is None:
            metadata = [{"source": "unknown", "page": 0} for _ in chunks]
        self.chunk_metadata.extend(metadata)

    def retrieve(self, query: str, k: int = 5) -> List[Tuple[str, dict]]:
        """Retrieve top-k similar chunks."""
        if self.index is None or len(self.chunks) == 0:
            return []

        query_embedding = self.embeddings.embed_query(query)
        query_array = np.array([query_embedding]).astype('float32')

        distances, indices = self.index.search(query_array, min(k, len(self.chunks)))

        results = []
        for idx in indices[0]:
            if idx < len(self.chunks):
                results.append((self.chunks[idx], self.chunk_metadata[idx]))

        return results

    def clear(self):
        """Clear the vector store."""
        self.index = None
        self.chunks = []
        self.chunk_metadata = []
