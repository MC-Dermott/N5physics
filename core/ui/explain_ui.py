"""Explain questions: the pupil types an answer, then ticks the SQA marking points it includes."""
import streamlit as st
from core.data.explain_questions_common import show_question_image

from core.db.tracker import save_practice_attempt


def render_explain(questions, key, user_id=None, qualification="", unit="", topic=""):
    from core.data.explain_questions import explain_score
    from core.data.explain_stats import explain_stats_caption

    from core.data.explain_tags import tag_for
    caption = explain_stats_caption(qualification, unit, topic)
    tag = tag_for(qualification, unit, topic)
    if tag:
        st.markdown(f"**{tag}**")
    if caption:
        st.caption(f"📊 {caption}")
    n = st.selectbox("Question", range(len(questions)),
                     format_func=lambda i: f"{i + 1}. {questions[i]['source']}", key=f"explain_pick_{key}")
    q, k = questions[n], f"explain_{key}_{n}"
    marks = len(q["points"])

    st.info(q["context"])
    show_question_image(st, q)
    st.markdown(f"**{q['question']}** ({marks} mark{'s' if marks != 1 else ''})")
    answer = st.text_area("Your answer:", key=f"{k}_answer")

    if st.button("Show marking points", type="primary", key=f"{k}_show"):
        if answer.strip():
            st.session_state[f"{k}_shown"] = True
        else:
            st.warning("Write your answer first.")
    if not st.session_state.get(f"{k}_shown"):
        return

    st.markdown("**Tick each point your answer includes** (one mark each):")
    if q["gate"]:
        st.caption("The first point must be correct, or no marks are awarded.")
    ticked = [st.checkbox(point, key=f"{k}_point{i}") for i, point in enumerate(q["points"])]
    if q["avoid"]:
        st.warning(f"Marking instructions: {q['avoid']}")
    mark = explain_score(q, ticked)
    st.markdown(f"### Your mark: {mark} / {marks}")
    if not user_id:
        return
    if st.session_state.get(f"{k}_saved") == mark:
        st.success("Mark saved.")
    elif st.button("Save my mark", type="primary", key=f"{k}_save"):
        save_practice_attempt(user_id, qualification, unit, topic, mark == marks, marks=mark, out_of=marks)
        st.session_state[f"{k}_saved"] = mark
        st.rerun()
