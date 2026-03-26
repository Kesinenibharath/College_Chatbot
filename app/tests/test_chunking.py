import sys
import os
from app.ingestion.document_loader import load_documents
from app.processing.text_chunker import chunk_text

docs = load_documents()
chunks = chunk_text(docs)

print(f"\n✅ Documents: {len(docs)}")
print(f"✅ Chunks: {len(chunks)}\n")

for c in chunks[:3]:
    print("Source:", c["source"])
    print(c["text"])
    print("-" * 50)