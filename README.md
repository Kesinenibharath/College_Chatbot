# 🎓 Smart College Chatbot using OCR + RAG + TinyLLaMA

A final-year **BTech project** that implements a **Smart College Academic Assistant** using **OCR**, **Retrieval-Augmented Generation (RAG)**, **FAISS**, **Sentence Transformers**, and a lightweight **TinyLLaMA GGUF model** running locally with `llama-cpp-python`.

The system is designed to help **students** and **administrators** query academic notices, exam schedules, fee notifications, timetables, regulations, and institutional documents through a conversational chatbot interface.

---

## 📌 Project Overview

Academic institutions generate a large number of heterogeneous documents such as:

- Academic regulations
- Examination notifications
- Fee circulars
- Timetables
- Notices
- Administrative announcements
- Scanned PDFs and image-based documents

Traditional search through these documents is often slow and inefficient.  
This project solves that problem by building a **college-focused conversational assistant** that can retrieve relevant information from institutional documents and answer queries in natural language.

The chatbot integrates:

- **OCR** for extracting text from scanned documents
- **Chunking** for document segmentation
- **Embeddings** for semantic representation
- **FAISS** for efficient retrieval
- **TinyLLaMA** for lightweight local answer generation
- **Streamlit UI** for user interaction

---

## 🚀 Features

- 🔐 **Secure Login System**
  - Separate **Admin** and **User** access
  - Password authentication

- 💬 **Multi-Chat Conversation History**
  - ChatGPT-style chat sessions
  - Persistent chat history per user

- 📄 **Document Ingestion**
  - Supports **PDFs**
  - Supports **image-based documents**
  - OCR fallback for scanned notices

- ✂️ **Text Chunking**
  - Memory-optimized semantic chunking

- 🧠 **Embeddings Generation**
  - Uses `sentence-transformers`

- 📦 **Vector Database**
  - Uses **FAISS** for semantic search

- 🔎 **Retriever Module**
  - Retrieves top relevant chunks for a user query

- 🤖 **RAG-based Answer Generation**
  - Combines retrieval with TinyLLaMA

- 🌐 **Interactive Streamlit UI**
  - Login page
  - Chat interface
  - Chat history
  - Knowledge base upload panel

- 📂 **Dynamic Document Upload**
  - New institutional documents can be uploaded from the UI

- 📄 **Source Transparency**
  - Retrieved source files are shown along with chatbot responses

---

## 🧠 System Architecture

The project follows a modular **OCR + RAG + LLM** pipeline:

```text
PDF / Image Documents
        ↓
Document Loader (OCR if needed)
        ↓
Text Chunking
        ↓
Embeddings Generation
        ↓
FAISS Vector Store
        ↓
Retriever
        ↓
TinyLLaMA (LLM)
        ↓
Final Answer + Sources

🛠️ Tech Stack
Backend / AI
Python
TinyLLaMA GGUF
llama-cpp-python
Sentence Transformers
FAISS
PyMuPDF
pytesseract
LangChain Text Splitters
Frontend / UI
Streamlit
Security / Storage
bcrypt (password hashing)
JSON (chat history / session storage)
📁 Project Structure
E:\College_Chatbot
│
├── app
│   ├── auth
│   │   ├── auth.py
│   │   └── users.json
│   │
│   ├── core
│   │   ├── config.py
│   │   ├── llm_loader.py
│   │   └── __init__.py
│   │
│   ├── embeddings
│   │   ├── embedder.py
│   │   └── __init__.py
│   │
│   ├── history
│   │   ├── chat_history.py
│   │   └── __init__.py
│   │
│   ├── ingestion
│   │   ├── document_loader.py
│   │   ├── ocr_test.py
│   │   └── __init__.py
│   │
│   ├── pipelines
│   │   ├── rag_pipeline.py
│   │   └── __init__.py
│   │
│   ├── processing
│   │   ├── text_chunker.py
│   │   └── __init__.py
│   │
│   ├── rag
│   │   └── __init__.py
│   │
│   ├── retrieval
│   │   ├── retriever.py
│   │   ├── vector_store.py
│   │   └── __init__.py
│   │
│   ├── tests
│   │   ├── test_llm.py
│   │   ├── test_chunking.py
│   │   ├── test_embedding.py
│   │   ├── test_indexing.py
│   │   ├── test_retriever.py
│   │   └── __init__.py
│   │
│   ├── ui
│   │   ├── chat_ui.py
│   │   └── __init__.py
│   │
│   └── __init__.py
│
├── data
│   ├── raw
│   ├── processed
│   ├── vectorstore
│   └── chats
│
├── models
│   └── tinyllama-1.1b-chat-v1.0.Q6_K.gguf
│
├── venv
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
⚙️ Installation
1️⃣ Clone the Repository
git clone https://github.com/your-username/College_Chatbot.git
cd College_Chatbot
2️⃣ Create Virtual Environment
Windows
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
📦 Requirements

Main dependencies used in this project:

streamlit
sentence-transformers
faiss-cpu
PyMuPDF
pytesseract
Pillow
llama-cpp-python
langchain
langchain-text-splitters
numpy
bcrypt
python-dotenv
📌 Additional Setup
🔹 Install Tesseract OCR

This project uses Tesseract OCR for scanned PDF and image text extraction.

Install Tesseract OCR and update the path in:

app/core/config.py

Example:

TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
🤖 Model Used

This project uses the lightweight local model:

tinyllama-1.1b-chat-v1.0.Q6_K.gguf
Place the model inside:
models/
Important Note

The model file is large and is not recommended to be pushed to GitHub.
Instead, download it manually and place it inside the models/ folder.

▶️ Running the Project
Run the Streamlit UI

From the project root:

$env:PYTHONPATH="."
streamlit run app/ui/chat_ui.py

Then open in browser:

http://localhost:8501
🔐 Default Login Roles
Student / User

Used for asking questions and viewing chat history.

Admin

Used for:

Uploading new documents
Running indexing
Managing the knowledge base

Admin and user credentials are stored in the authentication module.

🧪 Testing Individual Modules
Test LLM
python -m app.tests.test_llm
Test Chunking
python -m app.tests.test_chunking
Test Embeddings
python -m app.tests.test_embedding
Test Indexing
python -m app.tests.test_indexing
Test Retriever
python -m app.tests.test_retriever
🔄 Workflow of the System
1. Document Loading

Documents are loaded from the data/raw/ directory.

2. OCR Processing

If a PDF page contains no extractable text, OCR is applied using Tesseract.

3. Text Chunking

The extracted text is split into smaller semantic chunks for better retrieval.

4. Embedding Generation

Each chunk is converted into vector embeddings using sentence-transformers.

5. FAISS Indexing

Embeddings are stored inside a FAISS vector database for efficient similarity search.

6. Retrieval

When a user asks a question, the retriever fetches the most relevant chunks.

7. Answer Generation

TinyLLaMA uses the retrieved context to generate the final answer.

8. Source Display

The UI shows the retrieved source documents to maintain transparency.

💬 Example Queries

Users can ask questions such as:

What is the exam fee?
When is the last date for paying exam fees?
Show the supplementary exam notification
What are the academic regulations?
Give timetable details
What is the attendance requirement?
What is the fee structure?
What are the holiday circular details?
👥 User Roles
👤 Student / User
Login securely
Ask academic questions
View previous chat sessions
Access chatbot responses with source references
👨‍💼 Admin
Login securely
Upload new institutional documents
Trigger indexing from the UI
Expand and maintain the knowledge base
🔒 Security Features

This project includes:

Password-based authentication
Role-based access control
Session-based login
Persistent multi-chat history
Structured document source tracing
📸 Output Modules Demonstrated

The developed system includes the following interface modules:

Login Page
Student Login
Admin Login
Main Chatbot Interface
Multi-Chat History Sidebar
Knowledge Base Upload Interface
Document Upload Confirmation
Query Response with Retrieved Sources
🎯 Project Objectives

The key objectives of this project are:

To provide natural language access to college academic documents
To reduce manual searching through notices and circulars
To support OCR-based processing of scanned institutional files
To improve retrieval reliability using RAG
To build a lightweight, locally deployable academic assistant for college environments
📚 Academic Relevance

This project is academically significant because it demonstrates:

Conversational AI for institutional knowledge access
OCR-based heterogeneous document understanding
Retrieval-Augmented Generation for reliable answering
Lightweight local LLM deployment under hardware constraints
Transparent response generation with traceable sources
🧪 Hardware Constraints Considered

This project was specifically optimized for a low-resource environment:

Windows
8GB RAM
CPU-only system
VS Code development environment

To support this setup:

TinyLLaMA GGUF was used instead of large LLaMA models
Chunk sizes were optimized for memory efficiency
FAISS CPU indexing was used
Sentence-transformer embeddings were selected for lightweight semantic retrieval
👨‍🎓 Project Information
Project Title

Smart College Chatbot using OCR + RAG + LLM

Project Type

Final-Year BTech Project

Domain
Artificial Intelligence
Natural Language Processing
Information Retrieval
Conversational Systems
📄 Future Enhancements

Possible future improvements include:

Voice-based query support
Multilingual question answering
Better admin dashboard
User registration module
PDF preview in UI
Cloud deployment
Database integration instead of JSON storage
Fine-tuned academic LLM
📄 License

This project is intended for academic and educational use only.

🙌 Acknowledgment

This project demonstrates the integration of OCR, retrieval, vector search, and lightweight local language models to create a practical and privacy-preserving academic assistant for institutional use.


---

# ✅ AFTER PASTING

Save the file as:

```text
README.md

inside:

E:\College_Chatbot
✅ NEXT COMMANDS

After saving, run this in terminal:

cd E:\College_Chatbot
git add README.md
git commit -m "Added final README"