from models.qwen import ask_qwen


def general_agent(question: str) -> str:

    prompt= f"""
You are a helpful AI assistant.

Answer the user's question clearly and accuractely in two line only.

user question:
{question}
"""

    answer = ask_qwen(prompt)

    return answer

    