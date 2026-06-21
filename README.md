# RAG Knowledge Assistant

An end-to-end Retrieval-Augmented Generation project for searching internal engineering documentation and generating grounded answers.

## Why this project matters

Engineering teams lose time searching across documents, runbooks, onboarding notes, and architecture decisions. This project demonstrates how a RAG system can improve knowledge discovery while keeping responses grounded in retrieved source context.

## Features

- Document ingestion from markdown files
- Chunking and metadata extraction
- TF-IDF based local retrieval for easy demo
- LLM-ready answer generation interface
- FastAPI query API
- CLI ingestion and query support
- Tests, Dockerfile, and GitHub Actions CI

## Architecture

```text
Markdown documents
        |
        v
Chunking + metadata
        |
        v
Vector-style retrieval index
        |
        v
Top-k context retrieval
        |
        v
Grounded answer generation
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.cli --question "How do we monitor pipelines?"
uvicorn app.main:app --reload
```

## API

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question":"How do we monitor pipelines?"}'
```

## Resume talking points

- Built a RAG platform enabling contextual question answering over engineering documentation.
- Designed ingestion, chunking, retrieval, and grounded answer generation workflows.
- Improved knowledge discovery and reduced time spent searching documentation.
