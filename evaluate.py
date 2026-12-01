import re
import json
import os
from pathlib import Path
from datetime import datetime, timezone

from dotenv import load_dotenv
from google import genai

from rag.pipeline import answer_from_notes


# ==========================================
# 1. LOAD CONFIGURATION
# ==========================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=API_KEY)

NOTES_DIR = "notes"
QUESTIONS_FILE = "eval_questions.json"
REPORT_FILE = "evaluation_report.json"


# ==========================================
# 2. LOAD EVALUATION QUESTIONS
# ==========================================

def load_questions():

    with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    if not isinstance(questions, list) or not questions:
        raise ValueError("Evaluation dataset must be a non-empty list.")

    return questions


# ==========================================
# 3. EVALUATE ONE QUESTION
# ==========================================

def evaluate_question(item):

    question = item["question"]
    expected_source = item["expected_source"]
    expected_keywords = item["expected_keywords"]

    print("\n" + "=" * 60)
    print("Question:", question)

    try:

        answer, sources = answer_from_notes(
            client,
            question,
            notes_dir=NOTES_DIR,
            top_k=3
        )

        # Check expected source retrieval
        retrieved_files = list(
            dict.fromkeys(source["source"] for source in sources)
        )

        retrieval_passed = expected_source in retrieved_files

        # Check expected keywords in generated answer
        def normalize_text(text):

            text = text.lower()

            # Handle equivalent terminology
            text = re.sub(
                r"\bartificial intelligence\b",
                "ai",
                text
            )

            # Remove punctuation
            text = re.sub(r"[^\w\s]", " ", text)

            return " ".join(text.split())


        answer_normalized = normalize_text(answer)

        matched_keywords = [
            keyword
            for keyword in expected_keywords
            if normalize_text(keyword) in answer_normalized
        ]

        keyword_score = (
            len(matched_keywords) / len(expected_keywords)
            if expected_keywords else 1.0
        )

        answer_passed = keyword_score >= 0.75

        result = {
            "question": question,
            "expected_answer": item["expected_answer"],
            "generated_answer": answer,
            "expected_source": expected_source,
            "retrieved_sources": retrieved_files,
            "retrieval_passed": retrieval_passed,
            "matched_keywords": matched_keywords,
            "missing_keywords": [
                keyword
                for keyword in expected_keywords
                if keyword not in matched_keywords
            ],
            "keyword_score": round(keyword_score * 100, 2),
            "answer_passed": answer_passed,
            "overall_passed": retrieval_passed and answer_passed,
            "error": None
        }

    except Exception as error:

        result = {
            "question": question,
            "expected_source": expected_source,
            "retrieval_passed": False,
            "keyword_score": 0,
            "answer_passed": False,
            "overall_passed": False,
            "error": str(error)
        }

    print("Retrieval:", "PASS" if result["retrieval_passed"] else "FAIL")
    print("Keyword score:", result["keyword_score"], "%")
    print("Answer:", "PASS" if result["answer_passed"] else "FAIL")
    print("Overall:", "PASS" if result["overall_passed"] else "FAIL")

    return result


# ==========================================
# 4. RUN COMPLETE EVALUATION
# ==========================================

def run_evaluation():

    questions = load_questions()

    print("\nSTUDYBUDDY AI - EVALUATION")
    print("=" * 60)
    print("Total questions:", len(questions))

    results = []

    for item in questions:

        results.append(
            evaluate_question(item)
        )

    # Calculate evaluation metrics
    total = len(results)

    retrieval_passes = sum(
        result["retrieval_passed"]
        for result in results
    )

    answer_passes = sum(
        result["answer_passed"]
        for result in results
    )

    overall_passes = sum(
        result["overall_passed"]
        for result in results
    )

    retrieval_accuracy = retrieval_passes / total * 100

    answer_accuracy = answer_passes / total * 100

    overall_accuracy = overall_passes / total * 100

    average_keyword_score = sum(
        result["keyword_score"]
        for result in results
    ) / total

    # Build report
    report = {
        "project": "StudyBuddy AI",
        "evaluation_date": datetime.now(
            timezone.utc
        ).isoformat(),

        "total_questions": total,

        "metrics": {
            "retrieval_accuracy": round(retrieval_accuracy, 2),
            "answer_pass_rate": round(answer_accuracy, 2),
            "average_keyword_coverage": round(
                average_keyword_score, 2
            ),
            "overall_pass_rate": round(overall_accuracy, 2)
        },

        "passed": overall_passes,
        "failed": total - overall_passes,

        "results": results
    }

    # Save report
    with open(REPORT_FILE, "w", encoding="utf-8") as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Display summary
    print("\n" + "=" * 60)
    print("EVALUATION SUMMARY")
    print("=" * 60)

    print(f"Total questions: {total}")
    print(f"Passed: {overall_passes}")
    print(f"Failed: {total - overall_passes}")

    print(f"Retrieval accuracy: {retrieval_accuracy:.2f}%")
    print(f"Answer pass rate: {answer_accuracy:.2f}%")
    print(f"Average keyword coverage: {average_keyword_score:.2f}%")
    print(f"Overall pass rate: {overall_accuracy:.2f}%")

    print("\nReport saved to:", REPORT_FILE)


# ==========================================
# 5. MAIN
# ==========================================

if __name__ == "__main__":

    run_evaluation()
