"""Written (explain) questions: the pupil types an answer, sees the mark scheme and gives their own mark."""
import streamlit as st

from core.db.tracker import save_practice_attempt
from utils.written import marks_for

SELF_MARK_NOTE = "Explain questions are marked by you: write your answer, then compare it with the mark scheme."


def render_scheme(question):
    marks = marks_for(question)
    st.markdown(f"**Mark scheme — {marks} mark{'s' if marks != 1 else ''}**")
    st.markdown("\n".join(f"- **(1)** {point}" for point in question.metadata["points"]))
    st.caption("Give yourself a mark for each point your answer makes, in your own words.")
    if question.metadata.get("errors"):
        with st.expander("Answers that would not earn the marks"):
            st.markdown("\n".join(f"- {e}" for e in question.metadata["errors"]))


def _mark_radio(question, key):
    return st.radio("How many marks did you get?", list(range(marks_for(question) + 1)), index=None,
                    horizontal=True, key=key)


def render_written_practice(question, key, submitted_key, user_id, qualification):
    """key: unique to this question (or scenario part). submitted_key receives (answer, mark) once saved."""
    saved = st.session_state.get(submitted_key)
    if saved:
        answer, mark = saved
        st.markdown("**Your answer:**")
        st.info(answer)
        render_scheme(question)
        st.success(f"Your mark: {mark} / {marks_for(question)}")
        return

    shown_key = f"result_shown_{key}"
    answer = st.text_area("Your answer:", key=f"ans_text_{key}", disabled=bool(st.session_state.get(shown_key)))
    if not st.session_state.get(shown_key):
        if st.button("Show mark scheme", type="primary", key=f"scheme_{key}"):
            if answer.strip():
                st.session_state[shown_key] = answer
                st.rerun()
            else:
                st.warning("Write your answer first.")
        return

    render_scheme(question)
    mark = _mark_radio(question, f"ans_marks_{key}")
    if st.button("Save my mark", type="primary", key=f"save_{key}"):
        if mark is None:
            st.warning("Choose your mark first.")
            return
        st.session_state[submitted_key] = (st.session_state[shown_key], mark)
        if user_id:
            save_practice_attempt(user_id, qualification, question.topic, question.question_type,
                                  mark == marks_for(question), marks=mark, out_of=marks_for(question))
        st.rerun()


def written_test_response(question, key, saved):
    """The test-mode version. Returns (display_answer, result_type, {"awarded": mark}, question, raw),
    or None until the pupil has seen the mark scheme and chosen a mark."""
    key = f"{key}_{question.qid}"
    raw = saved[4] if saved else {}
    text_key = f"test_written_{key}"            # not a widget key, so it survives going back and forward
    if "answer" in raw:
        st.session_state.setdefault(text_key, raw["answer"])

    if text_key not in st.session_state:
        answer = st.text_area("Your answer:", key=f"test_text_{key}")
        if st.button("Show mark scheme", key=f"test_scheme_{key}"):
            st.session_state[text_key] = answer
            st.rerun()
        return None

    answer = st.session_state[text_key]
    st.markdown("**Your answer:**")
    st.info(answer or "(blank)")
    render_scheme(question)
    mark_key = f"test_marks_{key}"
    if "marks" in raw and mark_key not in st.session_state:
        st.session_state[mark_key] = raw["marks"]
    mark = _mark_radio(question, mark_key)
    if mark is None:
        return None
    return (answer, "correct" if mark == marks_for(question) else "self_marked", {"awarded": mark}, question,
            {"answer": answer, "marks": mark})
