from pydantic import BaseModel, Field
class EvaluationRequest(BaseModel):
    answer: str = Field(min_length=1, max_length=4000)
class EvaluationResponse(BaseModel):
    score: float
    summary: str
    weak_concepts: list[str]
    feedback: str
