import json


def generate_report():

    with open("results.json", "r", encoding="utf-8") as file:
        results = json.load(file)

    total_questions = len(results)

    total_correctness = 0
    total_relevance = 0
    total_groundedness = 0
    total_completeness = 0

    failed_cases = []

    for item in results:

        judge = item["judge_evaluation"]

        total_correctness += judge["correctness"]
        total_relevance += judge["relevance"]
        total_groundedness += judge["groundedness"]
        total_completeness += judge["completeness"]

        # Consider a case failed if any important score
        # is below 3.
        if (
            judge["correctness"] < 3
            or judge["relevance"] < 3
            or judge["groundedness"] < 3
            or judge["completeness"] < 3
        ):
            failed_cases.append(item)

    average_correctness = total_correctness / total_questions
    average_relevance = total_relevance / total_questions
    average_groundedness = total_groundedness / total_questions
    average_completeness = total_completeness / total_questions

    print("\n")
    print("=" * 50)
    print("             LLM EVALUATION")
    print("=" * 50)

    print(f"\nQuestions:       {total_questions}")

    print(
        f"Correctness:     {average_correctness:.2f} / 5"
    )

    print(
        f"Relevance:       {average_relevance:.2f} / 5"
    )

    print(
        f"Groundedness:    {average_groundedness:.2f} / 5"
    )

    print(
        f"Completeness:    {average_completeness:.2f} / 5"
    )

    print(
        f"Failed cases:    {len(failed_cases)}"
    )

    print("\n" + "=" * 50)

    # Show failed cases
    if failed_cases:

        print("\nFAILED CASES")
        print("=" * 50)

        for item in failed_cases:

            judge = item["judge_evaluation"]

            print(f"\nQuestion {item['id']}:")
            print(item["question"])

            print("\nGenerated Answer:")
            print(item["generated_answer"])

            print("\nScores:")
            print(
                "Correctness:",
                judge["correctness"]
            )

            print(
                "Relevance:",
                judge["relevance"]
            )

            print(
                "Groundedness:",
                judge["groundedness"]
            )

            print(
                "Completeness:",
                judge["completeness"]
            )

            print("\nReason:")
            print(judge["reason"])

    else:

        print("\nNo failed cases found.")

    print("\n" + "=" * 50)
    print("Evaluation report completed.")
    print("=" * 50)


if __name__ == "__main__":
    generate_report()