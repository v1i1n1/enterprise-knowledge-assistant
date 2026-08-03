from src.loaders.csv_loader import load_csv

documents = load_csv("data/csv")

print(f"\nTotal Documents: {len(documents)}")

if documents:

    print("\nFirst Document:\n")

    print(documents[0].page_content)

    print("\nMetadata:")

    print(documents[0].metadata)