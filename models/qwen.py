from langchain_ollama import ChatOllama


llm = ChatOllama(
    model="qwen3:0.6b",
    temperature=0
)


def ask_qwen(prompt: str) -> str:

    response = llm.invoke(prompt)

    return response.content

if __name__ == "__main__":

    response = ask_qwen(
        "Explain RAG in simple terms."
    )

    print(response)