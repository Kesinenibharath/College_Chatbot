from app.ingestion.document_loader import load_documents
from app.processing.text_chunker import chunk_text
from app.embeddings.embedder import Embedder
from app.retrieval.vector_store import create_vector_store, load_vector_store
from app.retrieval.retriever import Retriever
from app.core.llm_loader import generate_response


# -------------------------------
# INITIALIZE
# -------------------------------
def initialize_rag():
    loaded = load_vector_store()

    if loaded:
        print("✅ FAISS index loaded")
    else:
        print("⚠ No index found. Run indexing first.")


# -------------------------------
# INDEXING
# -------------------------------
def run_indexing():
    print("📄 Loading documents...")
    documents = load_documents()

    print("✂ Chunking text...")
    chunks = chunk_text(documents)

    print("🧠 Generating embeddings...")
    embedder = Embedder()
    texts = [c["text"] for c in chunks]
    embeddings = embedder.embed_texts(texts)

    print("📦 Creating FAISS index...")
    create_vector_store(embeddings, chunks)

    print("✅ Indexing completed!")


# -------------------------------
# QUERY
# -------------------------------
def ask_question(query):
    q = query.lower().strip()

    # -----------------------------
    # CASUAL
    # -----------------------------
    casual = ["how are you", "who are you", "what can you do", "thank you", "thanks"]

    if q in casual:
        return (
            "😊 I'm your smart college assistant. I can help with academics, fees, timetable, and notices.",
            []
        )

    # -----------------------------
    # GREETINGS
    # -----------------------------
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]

    if q in greetings:
        return (
            "Hello 👋 I'm your college assistant. How can I help you?",
            []
        )

    # -----------------------------
    # RETRIEVAL
    # -----------------------------
    retriever = Retriever(top_k=3)
    results = retriever.retrieve(query)

    # -----------------------------
    # CONTEXT BUILDING
    # -----------------------------
    context = "\n\n".join([r["text"] for r in results])

    if not context.strip():
        return (
            "⚠ This information is not available in the college knowledge base.",
            []
        )

    # -----------------------------
    # PROMPT
    # -----------------------------
    prompt = f"""
You are a helpful college assistant.

Use ONLY the context below to answer the question.
If the answer is not found, say:
"This information is not available in the college knowledge base."

Context:
{context}

Question:
{query}

Answer:
"""

    response = generate_response(prompt)

    return response, results