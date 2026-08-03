# ============================================
# File Name : csv_loader.py
# Purpose   : Load CSV files into LangChain Documents
# ============================================

from pathlib import Path

import pandas as pd

from langchain_core.documents import Document


def load_csv(csv_folder: str):

    documents = []

    csv_path = Path(csv_folder)

    csv_files = csv_path.glob("*.csv")

    for csv_file in csv_files:

        print(f"Loading: {csv_file.name}")

        df = pd.read_csv(csv_file)

        for index, row in df.iterrows():

            content = "\n".join(
                [f"{column}: {row[column]}" for column in df.columns]
            )

            document = Document(
                page_content=content,
                metadata={
                    "source": csv_file.name,
                    "row": index
                }
            )

            documents.append(document)

    print(f"\nTotal Records Loaded : {len(documents)}")

    return documents