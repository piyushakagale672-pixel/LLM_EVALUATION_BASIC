import json
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

MODEL_NAME = "gemini-3.6-flash"


def generate_answers():

    # Load evaluation dataset
    with open("dataset.json", "r", encoding="utf-8") as file:
        dataset = json.load(file)

    results = []

    for item in dataset:

        question = item["question"]

        print(f"\nProcessing question {item['id']}:")
        print(question)

        start_time = time.perf_counter()

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=question,
            config={
                "temperature": 0.1
            }
        )

        end_time = time.perf_counter()

        generated_answer = response.text

        # Collect token usage
        usage = response.usage_metadata

        result = {
            "id": item["id"],
            "question": question,
            "reference_answer": item["reference_answer"],
            "generated_answer": generated_answer,
            "latency_seconds": round(end_time - start_time, 3),
            "input_tokens": usage.prompt_token_count,
            "output_tokens": usage.candidates_token_count,
            "total_tokens": usage.total_token_count
        }

        results.append(result)

        print("Generated answer:")
        print(generated_answer)

    # Save results
    with open("results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print("\n===================================")
    print("Answer generation completed.")
    print("Results saved to results.json")
    print("===================================")


if __name__ == "__main__":
    generate_answers()