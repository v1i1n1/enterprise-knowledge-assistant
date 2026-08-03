from src.loaders.pdf_loader import load_pdf

documents = load_pdf("data/pdfs")

print(f"\nTotal Documents: {len(documents)}")

if documents:
    print("\nFirst Page Content:\n")
    print(documents[0].page_content[:500])

    print("\nMetadata:")
    print(documents[0].metadata)