CURRICULUM = {
    "physics": {"title": "Physics", "topics": [{"title": "Newton's Second Law", "concepts": ["force", "mass", "acceleration"], "content": "Newton's second law states that net force equals mass times acceleration: F = m a."}]},
    "mathematics": {"title": "Mathematics", "topics": [{"title": "Linear Equations", "concepts": ["variable", "coefficient", "equality"], "content": "A linear equation has variables to the first power and can be solved by applying inverse operations to both sides."}]},
}
def list_subjects(): return [{"id": key, "name": value["title"]} for key, value in CURRICULUM.items()]
def list_topics(subject_id: str): return [{"id": i, "title": t["title"], "concepts": t["concepts"]} for i, t in enumerate(CURRICULUM.get(subject_id, {}).get("topics", []))]
def find_topic(title: str) -> dict:
    for subject in CURRICULUM.values():
        for topic in subject["topics"]:
            if topic["title"].lower() == title.lower(): return topic
    return {"title": title, "concepts": ["understanding"], "content": f"This lesson introduces {title}."}
