import re
from markdown_loader import load_markdown_files


def chunk_markdown(documents):
    chunks = []

    for doc in documents:
        source = doc["source"]
        content = doc["content"]

        # Split by Markdown headings (#, ##, ###)
        sections = re.split(r'(?=^#{1,6}\s)', content, flags=re.MULTILINE)

        for section in sections:
            section = section.strip()

            if section:
                chunks.append({
                    "source": source,
                    "content": section
                })

    return chunks


if __name__ == "__main__":

    documents = load_markdown_files()

    chunks = chunk_markdown(documents)

    print(f"\nTotal Chunks: {len(chunks)}")

    for i, chunk in enumerate(chunks, start=1):
        print("\n" + "=" * 60)
        print(f"Chunk {i}")
        print("Source:", chunk["source"])
        print("-" * 60)
        print(chunk["content"])