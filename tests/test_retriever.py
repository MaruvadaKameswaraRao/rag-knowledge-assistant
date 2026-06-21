from app.ingestion import chunk_text
from app.retriever import LocalRetriever

def test_chunk_text():
    assert chunk_text("one two three", chunk_size=2) == ["one two", "three"]

def test_retriever_returns_result():
    chunks = [{"document": "test.md", "text": "Airflow pipelines use retries and monitoring"}]
    retriever = LocalRetriever(chunks)
    results = retriever.search("How are pipelines monitored?", top_k=1)
    assert results[0]["document"] == "test.md"
