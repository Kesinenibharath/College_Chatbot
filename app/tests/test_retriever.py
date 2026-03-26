from app.retrieval.retriever import Retriever

def main():
    retriever = Retriever(top_k=3)

    query = "when are exams scheduled?"

    results = retriever.retrieve(query)

    print("\n🔍 Retrieved Chunks:\n")

    for r in results:
        print("Score:", round(r["score"], 4))
        print("Source:", r["source"])
        print("Text:", r["text"])
        print("-" * 60)


if __name__ == "__main__":
    main()