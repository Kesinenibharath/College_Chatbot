from llama_cpp import Llama
import os
from app.core.config import MODEL_DIR

# Model path
MODEL_PATH = os.path.join(
    MODEL_DIR,
    "tinyllama-1.1b-chat-v1.0.Q6_K.gguf"
)

print("🔄 Loading LLM...")

# Load model
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=1024,        # optimized for 8GB RAM
    n_threads=4,
    n_batch=128,
    verbose=False
)

print("✅ LLM Loaded Successfully!\n")


def generate_response(prompt: str) -> str:
    """
    Generate response from TinyLLaMA model
    """

    output = llm(
        prompt,
        max_tokens=200,
        temperature=0.7,
        top_p=0.9,
        stop=["</s>"]
    )

    return output["choices"][0]["text"].strip()