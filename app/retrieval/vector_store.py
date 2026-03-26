import faiss
import numpy as np
import os
import pickle
from app.core.config import VECTORSTORE_DIR

index = None
stored_chunks = []

INDEX_FILE = os.path.join(VECTORSTORE_DIR, "faiss_index.bin")
CHUNKS_FILE = os.path.join(VECTORSTORE_DIR, "chunks.pkl")


def create_vector_store(embeddings, chunks):
    global index, stored_chunks

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)

    embeddings = np.array(embeddings).astype("float32")  # ✅ FIX

    index.add(embeddings)
    stored_chunks = chunks

    os.makedirs(VECTORSTORE_DIR, exist_ok=True)

    faiss.write_index(index, INDEX_FILE)

    with open(CHUNKS_FILE, "wb") as f:
        pickle.dump(chunks, f)


def load_vector_store():
    global index, stored_chunks

    if os.path.exists(INDEX_FILE):
        index = faiss.read_index(INDEX_FILE)

        with open(CHUNKS_FILE, "rb") as f:
            stored_chunks = pickle.load(f)

        return True

    return False


def search(query_embedding, k=3):
    global index

    if index is None:
        raise ValueError("❌ FAISS index not loaded. Call load_vector_store() first.")

    query_embedding = np.array(query_embedding).astype("float32").reshape(1, -1)  # ✅ FIX

    distances, indices = index.search(query_embedding, k)

    results = []

    for i, idx in enumerate(indices[0]):
        results.append({
            "chunk": stored_chunks[idx],
            "score": float(distances[0][i])
        })

    return results