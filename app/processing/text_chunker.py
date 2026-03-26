from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_text(documents):
    """Chunk documents using LangChain (better quality)"""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    chunks = []

    for doc in documents:
        text = doc["text"]   # IMPORTANT: must match loader
        source = doc["source"]

        split_texts = splitter.split_text(text)

        for i, chunk in enumerate(split_texts):
            chunks.append({
                "text": chunk,
                "source": source,
                "chunk_id": i
            })

    return chunks