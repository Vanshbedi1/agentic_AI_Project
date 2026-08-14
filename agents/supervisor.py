def route_request(
    question: str,
    has_document: bool = False
) -> str:

    if has_document:
        return "rag"

    return "general"

