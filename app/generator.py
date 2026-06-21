def generate_grounded_answer(question: str, sources: list) -> str:
    if not sources:
        return "I could not find relevant context in the knowledge base."

    source_names = ", ".join(sorted({s["document"] for s in sources}))
    combined_context = " ".join(s["text"] for s in sources)
    clipped = combined_context[:700]

    return (
        f"Based on the retrieved documentation ({source_names}), the answer to '{question}' is: "
        f"{clipped}"
    )
