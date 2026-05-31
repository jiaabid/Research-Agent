from agent import run_agent


def main():
    print("Research Agent — type your question (or 'quit' to exit).\n")

    while True:
        question = input("Question> ").strip()

        if not question:
            continue
        if question.lower() in {"quit", "exit", "q"}:
            print("Goodbye!")
            break

        answer = run_agent(question)
        print(answer)
        print()


if __name__ == "__main__":
    main()
