"""Question bank and interview sessions."""
from __future__ import annotations

import json
import random
from dataclasses import dataclass, field
from pathlib import Path

from .evaluate import Feedback, evaluate

DATA = Path(__file__).resolve().parents[1] / "data" / "questions.json"
DOMAINS = {
    "python": "Python", "machine-learning": "Machine learning", "deep-learning": "Deep learning",
    "llm": "LLMs & GenAI", "sql": "SQL", "behavioral": "Behavioural",
}
LEVELS = ["junior", "mid", "senior"]


def load_bank(path: Path = DATA) -> list[dict]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


@dataclass
class Session:
    questions: list[dict]
    answers: list[tuple[dict, str, Feedback]] = field(default_factory=list)

    @classmethod
    def create(cls, domains: list[str], level: str = "mid", n: int = 5, seed: int | None = None, bank: list[dict] | None = None):
        bank = bank or load_bank()
        allowed = LEVELS[: LEVELS.index(level) + 1]  # a mid interview can include junior questions
        pool = [q for q in bank if q["domain"] in domains and (q["level"] in allowed or q["level"] == "any")]
        rng = random.Random(seed)
        rng.shuffle(pool)
        # harder questions first within the level, then mix
        return cls(pool[:n])

    @property
    def done(self) -> bool:
        return len(self.answers) >= len(self.questions)

    @property
    def current(self) -> dict | None:
        return None if self.done else self.questions[len(self.answers)]

    def answer(self, text: str) -> Feedback:
        q = self.current
        fb = evaluate(q, text)
        self.answers.append((q, text, fb))
        return fb

    def summary(self) -> dict:
        by_domain: dict[str, list[int]] = {}
        for q, _, fb in self.answers:
            by_domain.setdefault(q["domain"], []).append(fb.score)
        avg = round(sum(fb.score for *_, fb in self.answers) / max(1, len(self.answers)))
        return {
            "average": avg,
            "by_domain": {DOMAINS[d]: round(sum(s) / len(s)) for d, s in by_domain.items()},
            "weakest": min(by_domain, key=lambda d: sum(by_domain[d]) / len(by_domain[d])) if by_domain else None,
        }

    def report_markdown(self) -> str:
        s = self.summary()
        lines = ["# Interview practice report", "", f"Average score: **{s['average']}/100**", ""]
        for d, v in s["by_domain"].items():
            lines.append(f"- {d}: {v}/100")
        for i, (q, a, fb) in enumerate(self.answers, 1):
            lines += ["", f"## {i}. {q['question']}", f"Score: {fb.score}/100 ({fb.grade})", "", "**Your answer:**", a or "_(empty)_"]
            if fb.missed:
                lines.append("**Missed:** " + "; ".join(fb.missed))
            for t in fb.tips:
                lines.append(f"- {t}")
            if q.get("model_answer"):
                lines += ["", "**Model answer:** " + q["model_answer"]]
        return "\n".join(lines)
