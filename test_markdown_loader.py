from src.loaders.markdown_loader import load_markdown

documents = load_markdown("data/markdown")

print(f"\nTotal Documents: {len(documents)}")

if documents:

    print("\nContent:\n")

    print(documents[0].page_content)

    print("\nMetadata:")

    print(documents[0].metadata)