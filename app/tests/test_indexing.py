from app.ingestion.document_loader import load_documents
from app.processing.text_chunker import chunk_text
from app.embeddings.embedder import Embedder
from app.retrieval.vector_store import create_vector_store, load_vector_store, search

# Step 1: Load + Chunk
docs = load_documents()
chunks = chunk_text(docs)

# Step 2: Embed
embedder = Embedder()
texts = [c["text"] for c in chunks]
embeddings = embedder.embed_texts(texts)

# Step 3: Create FAISS
create_vector_store(embeddings, chunks)

print("✅ FAISS index created!")

# Step 4: Load + Search
load_vector_store()

query = "exam timetable"
query_embedding = embedder.embed_query(query)

results = search(query_embedding, k=3)

print("\n🔍 Results:\n")

for r in results:
    print("Source:", r["source"])
    print(r["text"])
    print("-" * 50)