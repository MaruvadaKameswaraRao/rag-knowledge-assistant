from fastapi import FastAPI
from app.models import QueryRequest, QueryResponse, SourceChunk
from app.ingestion import build_chunks
from app.retriever import LocalRetriever
from app.generator import generate_grounded_answer

app = FastAPI(title="RAG Knowledge Assistant", version="1.0.0")
chunks = build_chunks("docs")
retriever = LocalRetriever(chunks)

@app.get("/health")
def health():
    return {"status": "ok", "documents_loaded": len(chunks)}

@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    results = retriever.search(request.question, request.top_k)
    answer = generate_grounded_answer(request.question, results)
    sources = [SourceChunk(**r) for r in results]
    return QueryResponse(answer=answer, sources=sources)
