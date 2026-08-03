from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


def load_pdf(pdf_folder: str):

    documents = []

    pdf_path = Path(pdf_folder)

    print(f"Searching in: {pdf_path.resolve()}")

    pdf_files = list(pdf_path.glob("*.pdf"))

    print(f"Found PDFs: {[file.name for file in pdf_files]}")

    for pdf_file in pdf_files:

        print(f"Loading: {pdf_file.name}")

        loader = PyPDFLoader(str(pdf_file))

        docs = loader.load()

        documents.extend(docs)

    print(f"Total Pages Loaded: {len(documents)}")

    return documents