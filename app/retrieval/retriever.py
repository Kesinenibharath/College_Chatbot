from app.embeddings.embedder import Embedder
from app.retrieval.vector_store import load_vector_store, search


class Retriever:
    def __init__(self, top_k=3):
        self.embedder = Embedder()
        self.top_k = top_k

        loaded = load_vector_store()
        if not loaded:
            raise ValueError("❌ Vector store not found. Run indexing first.")

    def retrieve(self, query):
        """Return top relevant chunks for a query"""

        query_embedding = self.embedder.embed_query(query)

        results = search(query_embedding, k=self.top_k)

        # Extract only chunk data (keep score optional)
        formatted_results = []

        for r in results:
            formatted_results.append({
                "text": r["chunk"]["text"],
                "source": r["chunk"]["source"],
                "score": r["score"]
            })

        return formatted_results