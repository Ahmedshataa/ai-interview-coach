import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from coach.evaluate import evaluate  # noqa: E402
from coach.session import DOMAINS, Session, load_bank  # noqa: E402

BANK = {q["id"]: q for q in load_bank()}


def test_bank_covers_all_domains():
    assert {q["domain"] for q in BANK.values()} == set(DOMAINS)
    for q in BANK.values():
        if q["domain"] != "behavioral":
            assert q["key_points"] and q["model_answer"]


def test_model_answers_score_well():
    # every model answer should cover most of its own key points
    for q in BANK.values():
        if q["domain"] != "behavioral":
            fb = evaluate(q, q["model_answer"])
            assert fb.score >= 70, (q["id"], fb.score, fb.missed)


def test_weak_answer_scores_low_with_tips():
    fb = evaluate(BANK["ml-bias-variance"], "it's about models")
    assert fb.score < 20 and fb.missed and fb.tips


def test_partial_answer_lists_missing_points():
    fb = evaluate(BANK["sql-joins"], "Inner join only returns rows that match in both tables, for example orders and customers.")
    assert 20 < fb.score < 80
    assert any("left" in m for m in fb.missed)


def test_behavioral_star():
    good = ("During my internship our chatbot gave wrong answers. My task was to fix retrieval. "
            "I built an evaluation set of 40 questions, I tested three chunk sizes and I switched to hybrid search. "
            "As a result accuracy went from 55% to 80%, and I learned to measure before changing things.")
    weak = "We worked hard and we fixed it."
    g, w = evaluate(BANK["bh-challenge"], good), evaluate(BANK["bh-challenge"], weak)
    assert g.score >= 80 and not g.missed
    assert w.score < 40 and "Action" in w.missed


def test_empty_answer():
    assert evaluate(BANK["py-gil"], "  ").score == 0


def test_session_flow():
    s = Session.create(["python", "sql"], "mid", n=4, seed=1)
    assert len(s.questions) == 4
    assert all(q["domain"] in {"python", "sql"} and q["level"] in {"junior", "mid"} for q in s.questions)
    while not s.done:
        s.answer(s.current["model_answer"])
    summ = s.summary()
    assert summ["average"] >= 70 and set(summ["by_domain"]) <= {"Python", "SQL"}
    assert "# Interview practice report" in s.report_markdown()
