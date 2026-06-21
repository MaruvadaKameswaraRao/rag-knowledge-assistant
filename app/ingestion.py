from pathlib import Path
from typing import List, Dict

def load_markdown_documents(path: str) -> List[Dict[str, str]]:
    docs = []
    for file_path in Path(path).glob("*.md"):
        docs.append({"document": file_path.name, "text": file_path.read_text()})
    return docs

def chunk_text(text: str, chunk_size: int = 600) -> List[str]:
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunks.append(" ".join(words[i:i + chunk_size]))
    return chunks

def build_chunks(path: str) -> List[Dict[str, str]]:
    chunks = []
    for doc in load_markdown_documents(path):
        for chunk in chunk_text(doc["text"]):
            chunks.append({"document": doc["document"], "text": chunk})
    return chunks
