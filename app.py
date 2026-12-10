"""Streamlit interview simulator."""
import streamlit as st

from coach import llm
from coach.session import DOMAINS, LEVELS, Session

st.set_page_config(page_title="AI Interview Coach", page_icon="🎤", layout="centered")
st.title("🎤 AI Interview Coach")
st.caption("Practice technical and behavioural interview questions and get instant feedback on every answer.")

with st.sidebar:
    st.header("Set up")
    domains = st.multiselect("Topics", list(DOMAINS), default=["machine-learning", "llm", "behavioral"], format_func=DOMAINS.get)
    level = st.select_slider("Level", LEVELS, value="mid")
    n = st.slider("Questions", 3, 10, 5)
    if st.button("Start interview", type="primary", disabled=not domains):
        st.session_state.s = Session.create(domains, level, n)
        st.session_state.last = None
    st.markdown("---")
    st.markdown("**Scoring**\n\nTechnical answers: coverage of the key points an interviewer listens for.\n\n"
                "Behavioural answers: the STAR structure (Situation, Task, Action, Result), ownership and evidence.")
    st.markdown(f"**LLM second opinion:** {'on' if llm.available() else 'off (set LLM_API_KEY to enable)'}")

s: Session | None = st.session_state.get("s")
if not s:
    st.info("Pick topics and a level on the left, then press **Start interview**.")
    st.stop()

st.progress(len(s.answers) / len(s.questions), text=f"Question {min(len(s.answers) + 1, len(s.questions))} of {len(s.questions)}")

last = st.session_state.get("last")
if last:
    q, a, fb = last
    with st.container(border=True):
        st.markdown(f"**{q['question']}**")
        c1, c2 = st.columns([1, 3])
        c1.metric("Score", f"{fb.score}/100", fb.grade)
        with c2:
            if fb.covered:
                st.success("Covered: " + "; ".join(fb.covered))
            if fb.missed:
                st.warning("Missed: " + "; ".join(fb.missed))
        for t in fb.tips:
            st.markdown(f"- {t}")
        if q.get("model_answer"):
            with st.expander("Model answer"):
                st.write(q["model_answer"])
        if q.get("follow_up"):
            st.caption("Likely follow-up: " + q["follow_up"])
        if llm.available():
            try:
                note = llm.second_opinion(q, a)
                if note:
                    st.info(note)
            except Exception as e:
                st.caption(f"LLM note skipped: {e}")

if not s.done:
    q = s.current
    st.subheader(q["question"])
    st.caption(f"{DOMAINS[q['domain']]} · {q['level']}")
    with st.form(key=f"q{len(s.answers)}", clear_on_submit=True):
        ans = st.text_area("Your answer", height=180, placeholder="Answer as you would out loud, in 2-4 sentences (or a short story for behavioural questions).")
        if st.form_submit_button("Submit answer", type="primary"):
            fb = s.answer(ans)
            st.session_state.last = (q, ans, fb)
            st.rerun()
else:
    summ = s.summary()
    st.header(f"Done. Average score: {summ['average']}/100")
    st.bar_chart(summ["by_domain"])
    if summ["weakest"]:
        st.markdown(f"Practice next: **{DOMAINS[summ['weakest']]}**.")
    st.download_button("Download full report (.md)", s.report_markdown(), file_name="interview-report.md")
