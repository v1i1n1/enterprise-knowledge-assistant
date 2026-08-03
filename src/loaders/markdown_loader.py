# ============================================
# File Name : markdown_loader.py
# Purpose   : Load Markdown files into LangChain Documents
# ============================================

from pathlib import Path

from langchain_core.documents import Document


def load_markdown(markdown_folder: str):

    documents = []

    md_path = Path(markdown_folder)

    md_files = md_path.glob("*.md")

    for md_file in md_files:

        print(f"Loading: {md_file.name}")

        with open(md_file, "r", encoding="utf-8") as file:

            content = file.read()

        document = Document(

            page_content=content,

            metadata={

                "source": md_file.name

            }

        )

        documents.append(document)

    print(f"\nTotal Markdown Files Loaded : {len(documents)}")

    return documents