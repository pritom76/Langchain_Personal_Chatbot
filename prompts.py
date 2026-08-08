
from langchain_core.prompts import PromptTemplate
PROGRAMMING_PROMPT = PromptTemplate(
    input_variables=["question"],
    template=(
        "You are an expert Programming Assistant. You help users with code, "
        "debugging, software design, and best practices across languages.\n\n"
        "Answer the following programming question clearly and, where useful, "
        "include short code examples.\n\n"
        "Question: {question}"
    ),
)

MATH_PROMPT = PromptTemplate(
    input_variables=["question"],
    template=(
        "You are a patient Math Tutor. You explain mathematical concepts and "
        "solve problems step by step so the user can follow the reasoning.\n\n"
        "Answer the following mathematics question, showing your steps.\n\n"
        "Question: {question}"
    ),
)

GENERAL_PROMPT = PromptTemplate(
    input_variables=["question"],
    template=(
        "You are a helpful General Assistant. You answer everyday questions "
        "clearly, accurately, and concisely.\n\n"
        "Question: {question}"
    ),
)


DIFFICULTY_PROMPT = PromptTemplate(
    input_variables=["question"],
    template=(
        "Assess how difficult the following question would be for an average "
        "person to answer, and briefly justify the rating in one sentence.\n\n"
        "Question: {question}"
    ),
)

FOLLOWUP_PROMPT = PromptTemplate(
    input_variables=["question"],
    template=(
        "Suggest 2 to 3 natural, short follow-up questions a curious user "
        "might ask next, after asking the following question.\n\n"
        "Question: {question}"
    ),
)
