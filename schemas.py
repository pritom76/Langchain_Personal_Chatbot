

from typing import List, Literal
from pydantic import BaseModel, Field


class StructuredAnswer(BaseModel):
    

    answer: str = Field(
        description="A direct, complete answer to the user's question."
    )
    summary: str = Field(
        description="A one to two sentence summary of the answer."
    )
    category: Literal["Programming", "Mathematics", "General"] = Field(
        description="The category the query was routed to."
    )
    keywords: List[str] = Field(
        description="Between 3 and 6 key terms relevant to the answer."
    )
    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="The model's confidence in the answer, from 0.0 to 1.0.",
    )


class DifficultyAssessment(BaseModel):
    """Secondary output produced in parallel: how hard the question is."""

    difficulty_level: Literal["Beginner", "Intermediate", "Advanced"] = Field(
        description="Estimated difficulty level of the user's question."
    )
    reasoning: str = Field(
        description="A short, one sentence explanation for the difficulty rating."
    )


class FollowUpQuestions(BaseModel):
    """Secondary output produced in parallel: suggested follow-up questions."""

    questions: List[str] = Field(
        description="2 to 3 relevant follow-up questions the user might ask next."
    )
