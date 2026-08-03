from src.loaders.document_loader import load_documents

documents = load_documents()

print(f"\nTotal Documents: {len(documents)}")

print("\nFirst Document:\n")

print(documents[0].page_content[:500])

print("\nMetadata:\n")

print(documents[0].metadata)