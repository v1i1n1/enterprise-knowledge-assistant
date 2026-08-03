# ============================================
# File Name : document_loader.py
# Purpose   : Load all supported document types
# ============================================

from src.loaders.pdf_loader import load_pdf
from src.loaders.csv_loader import load_csv
from src.loaders.markdown_loader import load_markdown


def load_documents():

    documents = []

    documents.extend(load_pdf("data/pdfs"))

    documents.extend(load_csv("data/csv"))

    documents.extend(load_markdown("data/markdown"))

    print(f"\nTotal Documents Loaded : {len(documents)}")

    return documents