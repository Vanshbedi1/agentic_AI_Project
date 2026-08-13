from graph.workflow import graph
from agents.rag_agent import build_rag

pdf = input(
    "\n PDF path( press Enter to skip): "
)

if pdf:

    print("\n Indexing PDF...")

    print(
        build_rag(pdf)
    )
while True:

    question = input(
        "\nAsk: "
    )

    if question.lower() == "exit":
        break

    result = graph.invoke(
        {
            "question": question,
            "answer": "",
            "route": ""
        }
    )

print(result["answer"])

