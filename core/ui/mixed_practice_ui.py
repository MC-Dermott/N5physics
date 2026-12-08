"""Self-start mixed practice on one unit: questions from all its topics in random order, marked one at a time
like Practice. The topic is only named once the question is answered, so pupils have to choose the method."""
import streamlit as st

from core.engine.question_factory import get_mixed_topics, make_mixed_practice_generator
from core.ui.practice_ui import clear_question_state, render_question

MIXED_PRACTICE = "Mixed Practice"


def _answered(question):
    if question.is_scenario:
        return all(st.session_state.get(f"sub_{question.qid}_part{i}") for i in range(len(question.parts)))
    return bool(st.session_state.get(f"sub_{question.qid}"))


def render_mixed_practice(unit, qualification, user_id=None):
    available = get_mixed_topics(qualification, unit)
    if len(available) < 2:
        st.info("This unit has only one topic, so there is nothing to mix. Use **Practice** instead.")
        return

    st.markdown("Questions from across the unit in random order. Decide which method each one needs: "
                "the topic is shown after you answer.")
    with st.expander("Choose topics (leave out any you haven't covered yet)"):
        chosen = st.multiselect("Topics included", available, default=available,
                                key=f"mixed_topics_{qualification}_{unit}", label_visibility="collapsed")
    if len(chosen) < 2:
        st.info("Pick at least two topics to mix.")
        return

    quiz = st.session_state.quiz
    selection = (qualification, unit, tuple(chosen))
    if quiz.get("mixed_selection") != selection:
        quiz.update(mixed_selection=selection, current_question=None,
                    mixed_generate=make_mixed_practice_generator(qualification, unit, chosen))

    def next_question():
        clear_question_state()
        quiz["mixed_topic"], quiz["current_question"] = quiz["mixed_generate"]()

    question = quiz.get("current_question")
    if not question:
        st.button("Start", type="primary", key="mixed_practice_start", on_click=next_question)
        return

    st.button("Skip / new question", key="mixed_practice_skip", on_click=next_question)
    st.divider()
    render_question(question, user_id, qualification)

    if _answered(question):
        st.caption(f"Topic: **{quiz['mixed_topic']}**")
        st.button("Next question", type="primary", key="mixed_practice_next", on_click=next_question)
