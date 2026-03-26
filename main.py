from app.pipelines.rag_pipeline import initialize_rag, run_indexing, ask_question

initialize_rag()

# Run only once if needed
# run_indexing()

while True:
    query = input("\n💬 Ask: ")

    if query.lower() == "exit":
        break

    answer, sources = ask_question(query)

    print("\n🤖 Answer:\n", answer)

    print("\n📚 Sources:")
    for s in sources:
        print("-", s["source"])