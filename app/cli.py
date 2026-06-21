import argparse
from app.ingestion import build_chunks
from app.retriever import LocalRetriever
from app.generator import generate_grounded_answer

def main():
    parser = argparse.ArgumentParser(description="Ask questions over local engineering docs")
    parser.add_argument("--question", required=True)
    parser.add_argument("--docs", default="docs")
    args = parser.parse_args()

    chunks = build_chunks(args.docs)
    retriever = LocalRetriever(chunks)
    sources = retriever.search(args.question)
    print(generate_grounded_answer(args.question, sources))
    print("\nSources:")
    for source in sources:
        print(f"- {source['document']} score={source['score']:.3f}")

if __name__ == "__main__":
    main()
