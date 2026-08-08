import os
import re
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableBranch, RunnableParallel

from prompts import (
    PROGRAMMING_PROMPT,
    MATH_PROMPT,
    GENERAL_PROMPT,
    DIFFICULTY_PROMPT,
    FOLLOWUP_PROMPT,
)

from schemas import (
    StructuredAnswer,
    DifficultyAssessment,
    FollowUpQuestions,
)

# Load .env
load_dotenv()

DEFAULT_MODEL = "llama-3.3-70b-versatile"


def get_llm(temperature: float = 0.3) -> ChatGroq:
    """Create Groq LLM."""

    print("Current Directory:", os.getcwd())
    print("ENV Exists:", os.path.exists(".env"))
    print("GROQ_API_KEY:", os.getenv("GROQ_API_KEY"))

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found. "
            "Add it to a .env file in the project root."
        )

    model_name = os.getenv("GROQ_MODEL", DEFAULT_MODEL)

    return ChatGroq(
        model=model_name,
        temperature=temperature,
        api_key=api_key,
    )


# ------------------------------------------------------------------
# Routing Logic
# ------------------------------------------------------------------

PROGRAMMING_KEYWORDS = [
    "code",
    "python",
    "java",
    "programming",
    "function",
    "bug",
    "debug",
    "algorithm",
    "compile",
    "error",
    "script",
    "loop",
    "variable",
    "api",
    "class",
    "sql",
    "javascript",
    "html",
    "css",
    "software",
    "array",
    "database",
    "framework",
    "library",
    "git",
]

PROGRAMMING_SYMBOLS = ["c++"]

MATH_KEYWORDS = [
    "solve",
    "equation",
    "calculate",
    "derivative",
    "integral",
    "algebra",
    "geometry",
    "matrix",
    "probability",
    "theorem",
    "math",
    "arithmetic",
    "calculus",
    "factorial",
    "logarithm",
]

_PROGRAMMING_PATTERN = re.compile(
    r"\b(" + "|".join(re.escape(k) for k in PROGRAMMING_KEYWORDS) + r")\b"
)

_MATH_PATTERN = re.compile(
    r"\b(" + "|".join(re.escape(k) for k in MATH_KEYWORDS) + r")\b"
)


def classify(question: str) -> str:
    q = question.lower()

    if (
        _PROGRAMMING_PATTERN.search(q)
        or any(sym in q for sym in PROGRAMMING_SYMBOLS)
    ):
        return "programming"

    if _MATH_PATTERN.search(q):
        return "math"

    return "general"


def is_programming(payload: dict) -> bool:
    return classify(payload["question"]) == "programming"


def is_math(payload: dict) -> bool:
    return classify(payload["question"]) == "math"


# ------------------------------------------------------------------
# Build Chain
# ------------------------------------------------------------------

def build_chain():

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        StructuredAnswer
    )

    difficulty_llm = llm.with_structured_output(
        DifficultyAssessment
    )

    followup_llm = llm.with_structured_output(
        FollowUpQuestions
    )

    answer_branch = RunnableBranch(
        (
            is_programming,
            PROGRAMMING_PROMPT | structured_llm,
        ),
        (
            is_math,
            MATH_PROMPT | structured_llm,
        ),
        GENERAL_PROMPT | structured_llm,
    )

    parallel_chain = RunnableParallel(
        structured_answer=answer_branch,
        difficulty=DIFFICULTY_PROMPT | difficulty_llm,
        follow_ups=FOLLOWUP_PROMPT | followup_llm,
    )

    return parallel_chain


# Build once
CHAIN = build_chain()


def run_chatbot(question: str) -> dict:

    result = CHAIN.invoke(
        {"question": question}
    )

    result["route"] = classify(question)

    return result