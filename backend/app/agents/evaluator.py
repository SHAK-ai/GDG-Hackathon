def evaluate_answer(answer: str, topic: str) -> dict:
    correct = len(answer.strip()) >= 3
    return {"correct": correct, "score": 1.0 if correct else 0.0, "feedback": "Good explanation." if correct else "Try explaining the idea in your own words."}
def summarize(results: list[dict], concepts: list[str]) -> dict:
    score = sum(r["score"] for r in results) / max(len(results), 1)
    return {"score": score, "summary": "Keep practicing the highlighted concepts." if score < 0.6 else "Strong understanding demonstrated.", "weak_concepts": concepts if score < 0.6 else []}
