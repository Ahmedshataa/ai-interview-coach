# AI Interview Coach

An interview simulator for AI and software roles. Pick topics and a level, answer questions one by one, and get a score, what you covered, what you missed, concrete tips and a model answer after every question. At the end you get a per-topic score and a downloadable report.


## Screenshots

| Feedback on a strong answer | ...and on a weak one | Final summary |
|---|---|---|
| ![Strong answer](docs/screenshots/coach-3-feedback.jpg) | ![Weak answer](docs/screenshots/coach-4-feedback.jpg) | ![Summary](docs/screenshots/coach-5-summary.jpg) |

## Topics

30 questions across 6 areas: **Python, Machine learning, Deep learning, LLMs & GenAI, SQL** and **Behavioural**, at junior, mid and senior level.

## How answers are scored

- **Technical:** each question lists the key points an interviewer listens for (for example, for bias-variance: underfitting, overfitting, the trade-off, and how to control it). The answer is scored on how many it covers, with a small bonus for a sensible length, and you see exactly which points were missed.
- **Behavioural:** answers are checked for the STAR structure (Situation, Task, Action, Result), for ownership ("I" over "we") and for evidence such as numbers.
- **Optional LLM second opinion** with LangChain: set `LLM_API_KEY` (any OpenAI-compatible endpoint, such as a free Groq key, with `LLM_BASE_URL` and `LLM_MODEL`) and install `langchain-openai`. Without a key the coach still works fully.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Tests

```bash
pytest -q
```

The tests check, among other things, that every model answer scores well against its own key points, and that weak and partial answers get the right feedback.

## Layout

```
data/build_questions.py   question bank source (questions, key points, model answers)
data/questions.json       generated from it
coach/evaluate.py         technical and STAR scoring with feedback
coach/session.py          interview sessions, summary and report
coach/llm.py              optional LangChain second opinion
app.py                    Streamlit app
```
