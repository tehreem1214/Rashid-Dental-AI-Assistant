from pathlib import Path

# Project root folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Knowledge base folder
KNOWLEDGE_BASE = BASE_DIR / "knowledge_base"


def load_markdown_files():
    documents = []

    # Check if folder exists
    if not KNOWLEDGE_BASE.exists():
        print(f"Error: Folder not found -> {KNOWLEDGE_BASE}")
        return documents

    # Read all markdown files
    for file in KNOWLEDGE_BASE.glob("*.md"):
        try:
            with open(file, "r", encoding="utf-8") as f:
                content = f.read()

            documents.append({
                "source": file.name,
                "content": content
            })

        except Exception as e:
            print(f"Error reading {file.name}: {e}")

    return documents


if __name__ == "__main__":

    print("=" * 60)
    print("BASE DIRECTORY:")
    print(BASE_DIR)

    print("\nKNOWLEDGE BASE:")
    print(KNOWLEDGE_BASE)

    print("\nFolder Exists:", KNOWLEDGE_BASE.exists())

    docs = load_markdown_files()

    print(f"\nTotal Documents: {len(docs)}")

    for doc in docs:
        print("\n" + "=" * 60)
        print("Source:", doc["source"])
        print("-" * 60)
        print(doc["content"])