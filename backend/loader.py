from pathlib import Path

KNOWLEDGE_BASE_PATH = Path("../knowledge_base")

def load_markdown_files():
    documents = []

    for file in KNOWLEDGE_BASE_PATH.glob("*.md"):
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()

        documents.append({
            "filename": file.name,
            "content": content
        })

    return documents