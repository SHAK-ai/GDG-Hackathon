from ..services.curriculum import find_topic
def build_lesson(topic: str, difficulty: str, weak_concepts: list[str]) -> dict:
    item = find_topic(topic); revision = [f"Quick revision: {c}" for c in weak_concepts if c in item["concepts"]]
    segments = [{"index": 0, "type": "heading", "text": item["title"]}] + [{"index": i + 1, "type": "explain", "text": item["content"]} for i in range(1)] + [{"index": 2, "type": "check", "text": f"What is the key idea in {item['title']}?"}]
    return {"topic": item["title"], "difficulty": difficulty, "concepts": item["concepts"], "revision": revision, "segments": segments}
