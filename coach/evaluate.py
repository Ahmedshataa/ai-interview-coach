"""Answer evaluation.

Technical answers are scored on how many of the question's key points they cover.
Behavioural answers are scored on the STAR structure (Situation, Task, Action, Result)
plus ownership and evidence. Both return a score out of 100 and concrete feedback.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

STAR = {
    "situation": ["when i was", "at my", "during", "in my", "we were", "the project", "context", "at the time", "last year", "while working"],
    "task": ["my task", "i was responsible", "i needed to", "i had to", "the goal", "my role", "was asked to", "our goal", "needed to"],
    "action": ["i decided", "i built", "i wrote", "i created", "i talked", "i set up", "i fixed", "i proposed", "i started", "i used", "i organized", "i asked", "i broke", "i tested", "i learned"],
    "result": ["as a result", "result", "in the end", "finally", "outcome", "we shipped", "it worked", "reduced", "improved", "increased", "saved", "delivered", "learned that", "lesson"],
}


@dataclass
class Feedback:
    score: int
    grade: str
    covered: list[str] = field(default_factory=list)
    missed: list[str] = field(default_factory=list)
    tips: list[str] = field(default_factory=list)


def _norm(text: str) -> str:
    return " " + re.sub(r"\s+", " ", text.lower()) + " "


def _grade(score: int) -> str:
    return "Strong" if score >= 80 else "Good" if score >= 60 else "Partial" if score >= 35 else "Needs work"


def _mentions(text: str, keyword: str) -> bool:
    kw = keyword.lower()
    if re.fullmatch(r"[a-z0-9 \-]+", kw):  # word-ish keyword: match at a word start, allow suffixes
        return re.search(rf"(?<![a-z0-9]){re.escape(kw)}", text) is not None
    return kw in text


def evaluate_technical(question: dict, answer: str) -> Feedback:
    text = _norm(answer)
    points = question["key_points"]
    covered = [p["point"] for p in points if any(_mentions(text, k) for k in p["keywords"])]
    missed = [p["point"] for p in points if p["point"] not in covered]
    coverage = len(covered) / len(points)
    words = len(answer.split())
    score = round(coverage * 90 + (10 if 25 <= words <= 250 else 5 if words >= 12 else 0))
    tips = []
    if words < 12:
        tips.append("Too short. Explain in 2-4 sentences, as if to a colleague.")
    elif words > 250:
        tips.append("Too long for a spoken answer. Lead with the definition, then one example.")
    if missed:
        tips.append("Add: " + "; ".join(missed[:2]) + ".")
    if not re.search(r"\b(for example|e\.g\.|such as|like)\b", text):
        tips.append("Give a concrete example. Interviewers remember examples.")
    return Feedback(min(score, 100), _grade(score), covered, missed, tips)


def evaluate_behavioral(answer: str) -> Feedback:
    text = _norm(answer)
    parts = {k: any(c in text for c in cues) for k, cues in STAR.items()}
    covered = [k.title() for k, ok in parts.items() if ok]
    missed = [k.title() for k, ok in parts.items() if not ok]
    i_count = len(re.findall(r"\bi\b", text))
    we_count = len(re.findall(r"\bwe\b", text))
    has_numbers = bool(re.search(r"\d", answer))
    words = len(answer.split())
    score = 18 * len(covered)  # up to 72
    score += 10 if i_count >= we_count else 4  # ownership
    score += 10 if has_numbers else 0  # evidence
    score += 8 if 80 <= words <= 350 else 3 if words >= 40 else 0
    tips = []
    for m in missed:
        tips.append({
            "Situation": "Set the scene in one sentence: where you were and what was going on.",
            "Task": "Say what you specifically had to achieve.",
            "Action": "Describe what *you* did, step by step, with 'I' verbs.",
            "Result": "End with the outcome and what you learned.",
        }[m])
    if i_count < we_count:
        tips.append("You say 'we' more than 'I'. Make your own part clear.")
    if not has_numbers:
        tips.append("Add a number if you can: time saved, users, accuracy, days to deliver.")
    if words < 80:
        tips.append("Too short. A good story answer is 1-2 minutes, about 150-300 words.")
    return Feedback(min(score, 100), _grade(score), covered, missed, tips)


def evaluate(question: dict, answer: str) -> Feedback:
    if not answer.strip():
        return Feedback(0, "Needs work", [], [], ["No answer given."])
    if question["domain"] == "behavioral":
        return evaluate_behavioral(answer)
    return evaluate_technical(question, answer)
