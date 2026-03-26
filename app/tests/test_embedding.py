from app.ingestion.document_loader import load_documents
from app.processing.text_chunker import chunk_text
from app.embeddings.embedder import Embedder

# Load + chunk
docs = load_documents()
chunks = chunk_text(docs)

texts = [c["text"] for c in chunks]

# Embed
embedder = Embedder()
embeddings = embedder.embed_texts(texts)

print(f"\n✅ Chunks: {len(texts)}")
print(f"✅ Embeddings shape: {embeddings.shape}")