# 🤖 LangChain Chatbot

A simple Streamlit chatbot built with LangChain LCEL and Groq. It demonstrates `RunnableBranch`, `RunnableParallel`, and Pydantic structured output.

## Features

*  **RunnableBranch** — routes questions to Programming, Mathematics, or General Assistant.
* ⚡ **RunnableParallel** — generates an answer, difficulty level, and follow-up questions together.
*  **Pydantic Output** — keeps all LLM responses structured and validated.
*  **Streamlit UI** — includes chat history, structured response details, and a clear chat option.
*  **Groq** — uses the fast `llama-3.3-70b-versatile` model by default.

## Project Structure

```text
project/
├── app.py
├── chatbot.py
├── prompts.py
├── schemas.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── assets/
```

## How It Works

The user question first goes through `RunnableBranch`, which selects a Programming, Mathematics, or General prompt.

The selected chain generates a structured answer using Pydantic. At the same time, `RunnableParallel` generates a difficulty assessment and some follow-up questions.

The final result contains:

```text
{
  structured_answer,
  difficulty,
  follow_ups
}
```

## Main Components

### RunnableBranch

Uses simple keyword-based classification to select the appropriate assistant.

```python
answer_branch = RunnableBranch(
    (is_programming, PROGRAMMING_PROMPT | structured_llm),
    (is_math, MATH_PROMPT | structured_llm),
    GENERAL_PROMPT | structured_llm,
)
```

### RunnableParallel

Runs the three response chains together:

```python
parallel_chain = RunnableParallel(
    structured_answer=answer_branch,
    difficulty=DIFFICULTY_PROMPT | difficulty_llm,
    follow_ups=FOLLOWUP_PROMPT | followup_llm,
)
```

### Pydantic Structured Output

The chatbot uses Pydantic models with `with_structured_output()` so that LLM responses follow predefined schemas.

## Installation

```bash
git clone <your-repo-url>
cd project

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get a Groq API key from [Groq Console](https://console.groq.com/keys?utm_source=chatgpt.com).

Run the application:

```bash
streamlit run app.py
```

The app will be available at `http://localhost:8501`.

## Notes

The project uses a simple keyword-based classifier to demonstrate `RunnableBranch`. It can later be replaced with an LLM-based classifier if needed.

API keys and `.env` files should not be committed to the repository.
