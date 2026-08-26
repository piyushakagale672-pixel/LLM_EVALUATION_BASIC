# Day 34 — LLM Evaluation Framework

A practical LLM evaluation framework built with the Gemini API. This project demonstrates how to evaluate generated answers using automatic metrics and LLM-as-a-Judge evaluation.

## 🎯 Project Goal

The goal is to objectively measure the quality of an LLM application instead of relying only on manual inspection.

```text
Evaluation Dataset
        ↓
Generate Answers
        ↓
Automatic Evaluation
        ↓
LLM-as-a-Judge
        ↓
Scores
        ↓
Evaluation Report
        ↓
Failed Case Analysis
```

## 🏗️ Project Structure

```text
llm-evaluation/
│
├── dataset.json
├── generate_answers.py
├── evaluator.py
├── judge.py
├── results.json
├── report.py
├── README.md
└── .gitignore
```

## 🔄 Evaluation Pipeline

### 1. Evaluation Dataset

`dataset.json` contains questions and reference answers.

```json
{
  "question": "What is RAG?",
  "reference_answer": "RAG stands for Retrieval-Augmented Generation..."
}
```

The dataset acts as the ground truth/reference set for offline evaluation.

### 2. Answer Generation

`generate_answers.py` sends every question to the Gemini API.

It stores:

* Question
* Reference answer
* Generated answer
* Input tokens
* Output tokens
* Total tokens
* Latency

### 3. Automatic Evaluation

`evaluator.py` performs basic automatic evaluation.

Metrics:

* Exact Match
* Keyword Overlap

These metrics demonstrate an important limitation of traditional evaluation: two answers can have the same meaning while using different words.

### 4. LLM-as-a-Judge

`judge.py` uses Gemini to evaluate each generated answer.

The judge scores:

* Correctness
* Relevance
* Groundedness
* Completeness

Each category is scored from 1 to 5.

The judge also provides a short explanation for the score.

### 5. Evaluation Report

`report.py` calculates the average scores and identifies failed cases.

Example:

```text
==================================================
             LLM EVALUATION
==================================================

Questions:       20
Correctness:     4.60 / 5
Relevance:       4.70 / 5
Groundedness:    4.50 / 5
Completeness:    4.40 / 5
Failed cases:    1
```

The actual scores depend on the generated responses.

## 📊 Evaluation Dimensions

### Correctness

Is the generated answer factually correct?

### Relevance

Does the answer directly address the question?

### Groundedness

Is the generated answer supported by the available reference information?

### Completeness

Does the answer contain the important information required by the reference answer?

## 📚 Traditional Metrics

This project introduces:

### Exact Match

Checks whether the normalized generated answer exactly matches the reference answer.

Useful for tasks where an exact answer is expected, but not ideal for open-ended generation.

### Keyword Overlap

Measures how many words from the reference answer also appear in the generated answer.

Useful as a simple baseline, but it does not fully capture semantic meaning.

### BLEU / ROUGE / F1

These metrics were studied conceptually as traditional NLP evaluation techniques.

They can be useful for specific tasks, but lexical overlap alone is insufficient for evaluating many modern LLM applications.

## 🤖 LLM-as-a-Judge

The project uses an LLM to evaluate another LLM-generated answer.

```text
Question
   +
Reference Answer
   +
Generated Answer
        ↓
    Judge LLM
        ↓
Correctness
Relevance
Groundedness
Completeness
        ↓
      Score
```

### Important limitation

An LLM judge is not absolute ground truth.

The judge can itself:

* Make mistakes
* Be inconsistent
* Have biases
* Misinterpret an answer

Therefore, production systems should combine automated evaluation with human inspection and carefully designed evaluation datasets.

## 🧠 Important Concepts Learned

* Offline evaluation
* Online evaluation
* Correctness
* Relevance
* Groundedness / Faithfulness
* Completeness
* Hallucination
* Exact Match
* Keyword-based evaluation
* BLEU
* ROUGE
* F1
* LLM-as-a-Judge
* Evaluation datasets
* Failed-case analysis
* Model/application version comparison

## 🏭 Production AI Insight

An LLM application should not be evaluated only by its average quality score.

When comparing two versions, consider:

```text
Quality
+
Latency
+
Cost
+
Safety
+
Failure Rate
```

For example:

```text
Version A
Quality: 82%
Latency: 1.2s
Cost:    Low

Version B
Quality: 87%
Latency: 3.8s
Cost:    High
```

A higher quality score does not automatically mean Version B is the better production choice.

## 🔐 API Key Security

The Gemini API key is loaded through an environment variable.

Example `.env`:

```text
GEMINI_API_KEY=your_api_key_here
```

The `.env` file is excluded using `.gitignore`.

**Never commit API keys or other secrets to GitHub.**

## ⚙️ Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install google-genai python-dotenv
```

## 🔑 Configuration

Create a `.env` file:

```text
GEMINI_API_KEY=your_api_key_here
```

## ▶️ Running the Project

### Step 1 — Generate answers

```bash
python generate_answers.py
```

### Step 2 — Run automatic evaluation

```bash
python evaluator.py
```

### Step 3 — Run LLM-as-a-Judge

```bash
python judge.py
```

### Step 4 — Generate the report

```bash
python report.py
```

## 📝 Key Learning

LLM evaluation is not simply:

```text
Question
   ↓
Answer
   ↓
Correct / Incorrect
```

Modern AI systems require evaluation across multiple dimensions:

```text
Correctness
Relevance
Groundedness
Completeness
Safety
       ↓
Overall System Quality
```

For future RAG systems, evaluation will become even more important because we will need to separately evaluate:

```text
Retrieval Quality
       +
Answer Quality
       +
Groundedness
```

## 🚀 Future Improvements

Possible extensions include:

* Larger evaluation datasets
* Semantic similarity metrics
* BLEU / ROUGE integration
* Human evaluation
* Safety evaluation
* RAG retrieval evaluation
* Retrieval Precision / Recall
* Automated regression testing
* Comparing multiple LLM models
* Comparing multiple prompt versions
* Evaluation dashboards
