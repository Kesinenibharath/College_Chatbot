from app.core.llm_loader import generate_response

print("🤖 Chatbot Ready! (type 'exit' to quit)\n")

while True:
    query = input("🧠 Ask: ")

    if query.lower() == "exit":
        break

    response = generate_response(query)

    print("\n🤖 Answer:\n", response, "\n")