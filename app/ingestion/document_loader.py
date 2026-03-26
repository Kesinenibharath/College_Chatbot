import os
import fitz
import pytesseract
from PIL import Image
from app.core.config import RAW_DATA_DIR, TESSERACT_CMD

pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD


def load_documents():
    documents = []

    for file in os.listdir(RAW_DATA_DIR):

        file_path = os.path.join(RAW_DATA_DIR, file)

        if file.endswith(".pdf"):

            doc = fitz.open(file_path)

            for page_num, page in enumerate(doc):

                text = page.get_text()

                # OCR fallback
                if not text.strip():
                    pix = page.get_pixmap()
                    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                    text = pytesseract.image_to_string(img)

                if text.strip():  # avoid empty pages
                    documents.append({
                        "text": text,
                        "source": file,
                        "page": page_num   # 🔥 useful later
                    })

        elif file.endswith((".png", ".jpg", ".jpeg")):

            img = Image.open(file_path)
            text = pytesseract.image_to_string(img)

            if text.strip():
                documents.append({
                    "text": text,
                    "source": file
                })

    return documents