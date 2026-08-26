import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

MODEL_NAME = "gemini-3.6-flash"


def judge_answer(question, reference, generated):

    prompt = f"""
You are an LLM evaluation judge.

Evaluate the generated answer against the question
and reference answer.

Question:
{question}

Reference Answer:
{reference}

Generated Answer:
{generated}

Give a score from 1 to 5 for each category:

Correctness:
Is the generated answer factually correct?

Relevance:
Does it directly answer the question?

Groundedness:
Is the answer supported by the reference answer?

Completeness:
Does the answer contain the important information
from the reference answer?

Return ONLY valid JSON:

{{
    "correctness": 1,
    "relevance": 1,
    "groundedness": 1,
    "completeness": 1,
    "reason": "short explanation"
}}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={
            "temperature": 0.0,
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)


def main():

    # Load generated answers
    with open("results.json", "r", encoding="utf-8") as file:
        results = json.load(file)

    total_correctness = 0
    total_relevance = 0
    total_groundedness = 0
    total_completeness = 0

    for item in results:

        print(f"\nEvaluating Question {item['id']}...")

        evaluation = judge_answer(
            item["question"],
            item["reference_answer"],
            item["generated_answer"]
        )

        # Add judge result to the existing record
        item["judge_evaluation"] = evaluation

        total_correctness += evaluation["correctness"]
        total_relevance += evaluation["relevance"]
        total_groundedness += evaluation["groundedness"]
        total_completeness += evaluation["completeness"]

    question_count = len(results)

    average_correctness = total_correctness / question_count
    average_relevance = total_relevance / question_count
    average_groundedness = total_groundedness / question_count
    average_completeness = total_completeness / question_count

    # Save updated results
    with open("results.json", "w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n" + "=" * 60)
    print("              LLM EVALUATION")
    print("=" * 60)

    print("\nQuestions:", question_count)

    print(
        "Correctness:",
        round(average_correctness, 2),
        "/ 5"
    )

    print(
        "Relevance:",
        round(average_relevance, 2),
        "/ 5"
    )

    print(
        "Groundedness:",
        round(average_groundedness, 2),
        "/ 5"
    )

    print(
        "Completeness:",
        round(average_completeness, 2),
        "/ 5"
    )

    print("\nResults saved to results.json")

    print("=" * 60)


if __name__ == "__main__":
    main()