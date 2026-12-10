"""Optional LLM second opinion (LangChain). The coach works fully without it.

Set LLM_API_KEY (and LLM_BASE_URL / LLM_MODEL for any OpenAI-compatible endpoint,
for example a free Groq key) and install langchain-openai.
"""
from __future__ import annotations

import os

SYSTEM = (
    "You are a fair technical interviewer. Given a question, the key points a strong answer covers, "
    "and the candidate's answer, reply in at most 3 sentences: what was good, what was wrong or missing, "
    "and one sentence they could add. Do not invent facts about the candidate."
)


def available() -> bool:
    if not os.getenv("LLM_API_KEY"):
        return False
    try:
        import langchain_openai  # noqa: F401
    except ImportError:
        return False
    return True


def second_opinion(question: dict, answer: str) -> str | None:
    if not available() or not answer.strip():
        return None
    from langchain_core.messages import HumanMessage, SystemMessage
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.getenv("LLM_BASE_URL"),
                     model=os.getenv("LLM_MODEL", "llama-3.1-8b-instant"), temperature=0.2)
    points = "; ".join(p["point"] for p in question["key_points"]) or "STAR structure: situation, task, action, result"
    msg = f"Question: {question['question']}\nKey points: {points}\nAnswer: {answer}"
    return llm.invoke([SystemMessage(SYSTEM), HumanMessage(msg)]).content
