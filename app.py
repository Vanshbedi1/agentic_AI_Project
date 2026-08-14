from agents.supervisor import route_request
from agents.general_agent import general_agent
from agents.rag_agent import index_document, rag_agent

def main():

    print("=" * 50)
    print(" MULTIMODAL AI ASSISTANT")
    print("=" * 50)

    pdf_path = input(
        "\nPDF path (press Enter to skip)"
    )

    has_document = False

    if pdf_path:

        print("\nIndexing PDF...")

        chunks = index_document(pdf_path)

        has_document = True

    while True:

        question = input("\nAsk: ")

        if question.lower() == "exit":
            break

        route = route_request(question, has_document)

        print(f"\nAgent: {route}")

        if route == "rag":

            answer = rag_agent(question)

        else:

            answer = general_agent(question)

            print("\nAI:")
            print(answer)


if __name__ == "__main__":
    main()