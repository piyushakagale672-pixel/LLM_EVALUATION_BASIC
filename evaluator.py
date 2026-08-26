import json
import re


def normalize_text(text):
    """
    Normalize text so that small formatting differences
    don't affect the comparison.
    """
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def exact_match(reference, generated):
    """
    Check whether the normalized answers are exactly equal.
    """

    reference = normalize_text(reference)
    generated = normalize_text(generated)

    return reference == generated


def keyword_overlap(reference, generated):
    """
    Calculate how many important words from the reference
    also appear in the generated answer.
    """

    reference_words = set(normalize_text(reference).split())
    generated_words = set(normalize_text(generated).split())

    if not reference_words:
        return 0.0

    common_words = reference_words.intersection(generated_words)

    score = len(common_words) / len(reference_words)

    return round(score, 3)


def evaluate():

    with open("results.json", "r", encoding="utf-8") as file:
        results = json.load(file)

    evaluated_results = []

    for item in results:

        reference = item["reference_answer"]
        generated = item["generated_answer"]

        exact = exact_match(reference, generated)

        keyword_score = keyword_overlap(
            reference,
            generated
        )

        evaluation = {
            **item,
            "exact_match": exact,
            "keyword_overlap": keyword_score
        }

        evaluated_results.append(evaluation)

        print("\n" + "=" * 60)
        print(f"Question {item['id']}")
        print("=" * 60)

        print("\nReference:")
        print(reference)

        print("\nGenerated:")
        print(generated)

        print("\nExact Match:", exact)

        print("Keyword Overlap:", keyword_score)

    # Save evaluated results
    with open(
        "results.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            evaluated_results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n" + "=" * 60)
    print("Automatic evaluation completed.")
    print("=" * 60)


if __name__ == "__main__":
    evaluate()