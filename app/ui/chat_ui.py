import os
import streamlit as st
from datetime import datetime

# RAG
from app.pipelines.rag_pipeline import ask_question, run_indexing, initialize_rag

# AUTH
from app.auth.auth import authenticate

# HISTORY (MULTI CHAT)
from app.history.chat_history import (
    list_chats, load_chat, save_chat, create_new_chat
)

# CONFIG
from app.core.config import RAW_DATA_DIR

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="🎓 College Assistant Bot",
    layout="wide"
)

# --------------------------------------------------
# 🔐 LOGIN
# --------------------------------------------------
if "user" not in st.session_state:

    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = authenticate(username, password)

        if user:
            st.session_state.user = user
            st.success("Login successful ✅")
            st.rerun()
        else:
            st.error("Invalid credentials ❌")

    st.stop()

# --------------------------------------------------
# USER INFO
# --------------------------------------------------
user = st.session_state.user
username = user["username"]
role = user["role"]

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.title("🎓 Smart College Academic Assistant")
st.success("✅ System Ready - Ask your questions!")

# --------------------------------------------------
# INITIALIZE RAG
# --------------------------------------------------
if "rag_ready" not in st.session_state:
    try:
        initialize_rag()
        st.session_state.rag_ready = True
    except:
        st.session_state.rag_ready = False

# --------------------------------------------------
# MULTI CHAT SYSTEM
# --------------------------------------------------
if "chat_id" not in st.session_state:
    chats = list_chats(username)
    st.session_state.chat_id = chats[0] if chats else create_new_chat(username)

# Sidebar Chat List
st.sidebar.write(f"👤 {username} ({role})")
st.sidebar.markdown("### 💬 Chats")

chats = list_chats(username)

if chats:
    selected_chat = st.sidebar.selectbox("Select Chat", chats)
    st.session_state.chat_id = selected_chat
else:
    st.session_state.chat_id = create_new_chat(username)

# New Chat Button
if st.sidebar.button("➕ New Chat"):
    new_chat = create_new_chat(username)
    st.session_state.chat_id = new_chat
    st.session_state.messages = []
    st.rerun()

# Load chat messages
if "messages" not in st.session_state:
    st.session_state.messages = load_chat(username, st.session_state.chat_id)

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------
st.sidebar.markdown("### 📂 Knowledge Base")

uploaded_file = st.sidebar.file_uploader("Upload document")

if uploaded_file:
    save_path = os.path.join(RAW_DATA_DIR, uploaded_file.name)

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.sidebar.success("✅ File uploaded")

# --------------------------------------------------
# ADMIN PANEL
# --------------------------------------------------
if role == "admin":
    st.sidebar.markdown("### 🔧 Admin Panel")

    if st.sidebar.button("⚙ Run Indexing"):
        with st.spinner("Indexing documents..."):
            run_indexing()

        st.session_state.rag_ready = True
        st.sidebar.success("✅ Indexing completed")

# --------------------------------------------------
# CLEAR CHAT
# --------------------------------------------------
if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    save_chat(username, st.session_state.chat_id, [])
    st.rerun()

# --------------------------------------------------
# DISPLAY CHAT
# --------------------------------------------------
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

        # Show sources
        if msg["role"] == "assistant" and msg.get("sources"):
            with st.expander("📄 Sources"):
                for s in msg["sources"]:
                    if "score" in s:
                        st.write(f"📄 {s['source']} (score: {round(s['score'], 3)})")
                    else:
                        st.write(f"📄 {s['source']}")

# --------------------------------------------------
# USER INPUT
# --------------------------------------------------
query = st.chat_input("Ask your college-related question...")

if query:

    if not st.session_state.get("rag_ready", False):
        st.warning("⚠ Please run indexing first")
        st.stop()

    # -------------------------
    # SAVE USER MESSAGE
    # -------------------------
    user_msg = {
        "role": "user",
        "content": query,
        "time": str(datetime.now())
    }

    st.session_state.messages.append(user_msg)

    with st.chat_message("user"):
        st.markdown(query)

    # -------------------------
    # GENERATE RESPONSE
    # -------------------------
    with st.chat_message("assistant"):

        with st.spinner("Thinking... 🤖"):
            response, sources = ask_question(query)

        st.markdown(response)

        if sources:
            with st.expander("📄 Sources"):
                for s in sources:
                    if "score" in s:
                        st.write(f"📄 {s['source']} (score: {round(s['score'], 3)})")
                    else:
                        st.write(f"📄 {s['source']}")

    # -------------------------
    # SAVE ASSISTANT MESSAGE
    # -------------------------
    assistant_msg = {
        "role": "assistant",
        "content": response,
        "sources": sources,
        "time": str(datetime.now())
    }

    st.session_state.messages.append(assistant_msg)

    # -------------------------
    # SAVE CHAT (IMPORTANT)
    # -------------------------
    save_chat(username, st.session_state.chat_id, st.session_state.messages)