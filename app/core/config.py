import os

# Tesseract path for Windows
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Base directory (FIXED)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Data folders
RAW_DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DATA_DIR = os.path.join(BASE_DIR, "data", "processed")
VECTORSTORE_DIR = os.path.join(BASE_DIR, "data", "vectorstore")

# Model folder
MODEL_DIR = os.path.join(BASE_DIR, "models")