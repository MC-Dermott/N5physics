import streamlit as st

from core.ui.feedback_ui import check_answer, render_diagram, render_feedback, render_working
from core.ui.scaffold_ui import render_scaffold, render_widget
from core.ui.graph_mcq_ui import render_main_graph, render_option_grid, render_correct_option
from core.db.tracker import save_practice_attempt
from core.ui.written_ui import render_written_practice
from utils.written import WRITTEN
from core.data.examples import (
    example_for_question, format_example, get_canonical_question, notes_for,
)
from utils.notes import format_math
from core.ui.equation_sheet import render_equation_button


def _render_notes(question, label="📚 Notes"):
    if question.notes:
        with st.expander(label):
            st.markdown(format_math(question.notes))


_UNIT_HINT = ("Use `/` for per and `^2` for squared — e.g. `m/s`, `m/s^2`. Units are not case sensitive. "
              "Powers of ten can be typed as `3.2x10^-19` or `3.2e-19`.")


def _render_answer_input(question, suffix=""):
    if question.unit:
        col1, col2 = st.columns([3, 2])
        with col1:
            answer = st.text_input("Your answer:", key=f"ans_{question.qid}_{suffix}")
        with col2:
            unit_input = st.text_input("Units:", key=f"unit_{question.qid}_{suffix}",
                                       placeholder="e.g. m/s")
        st.caption(_UNIT_HINT)
    else:
        answer = st.text_input("Your answer:", key=f"ans_{question.qid}_{suffix}")
        unit_input = None
    return answer, unit_input


# =========================================================
# Single question (non-scenario)
# =========================================================

def _check_classification(selected, question):
    if selected == question.correct_answer:
        return "correct", None
    for d in question.distractors:
        if d["value"] == selected:
            return "distractor", d
    return "incorrect", None


def _render_single(question, user_id, qualification):
    submitted_key = f"sub_{question.qid}"

    if not st.session_state.get(submitted_key):
        render_widget(question)

    st.markdown(question.question_text)
    render_diagram(question)
    st.write("")

    q_type = question.metadata.get("type")
    if q_type == WRITTEN:
        if question.metadata.get("main_figure") is not None:
            render_main_graph(question)
        render_written_practice(question, str(question.qid), submitted_key, user_id, qualification)
        return
    is_classification = q_type == "classification"
    is_graph_mcq = q_type == "graph_mcq"

    if question.metadata.get("main_figure") is not None:
        render_main_graph(question)
        st.write("")

    if not st.session_state.get(submitted_key):
        render_scaffold(question)

        if is_graph_mcq:
            render_option_grid(question, key_prefix=f"practice_{question.qid}")
            labels = question.metadata.get("options", [])
            selected = st.radio("Select your answer:", labels,
                                key=f"radio_{question.qid}", index=None, horizontal=True)
            if st.button("Submit Answer", key=f"submit_{question.qid}", type="primary"):
                if selected is not None:
                    st.session_state[submitted_key] = selected
                    result, distractor = _check_classification(selected, question)
                    st.session_state[f"result_{question.qid}"] = (result, distractor)
                    if user_id:
                        save_practice_attempt(user_id, qualification, question.topic,
                                              question.question_type, result == "correct")
                    st.rerun()
                else:
                    st.warning("Please select an answer before submitting.")
        elif is_classification:
            options = question.metadata.get(
                "options",
                [question.correct_answer] + [d["value"] for d in question.distractors],
            )
            selected = st.radio("Select your answer:", options, key=f"radio_{question.qid}", index=None,
                                horizontal=question.metadata.get("horizontal", False))
            if st.button("Submit Answer", key=f"submit_{question.qid}", type="primary"):
                if selected is not None:
                    st.session_state[submitted_key] = selected
                    result, distractor = _check_classification(selected, question)
                    st.session_state[f"result_{question.qid}"] = (result, distractor)
                    if user_id:
                        save_practice_attempt(user_id, qualification, question.topic,
                                              question.question_type, result == "correct")
                    st.rerun()
                else:
                    st.warning("Please select an answer before submitting.")
        else:
            answer, unit_input = _render_answer_input(question)
            if st.button("Submit Answer", key=f"submit_{question.qid}", type="primary"):
                if answer.strip():
                    st.session_state[submitted_key] = answer
                    result, distractor = check_answer(answer, question, unit_input=unit_input)
                    st.session_state[f"result_{question.qid}"] = (result, distractor)
                    if user_id:
                        save_practice_attempt(user_id, qualification, question.topic,
                                              question.question_type, result == "correct")
                    st.rerun()
                else:
                    st.warning("Please enter an answer before submitting.")
    else:
        result, distractor = st.session_state.get(f"result_{question.qid}", ("incorrect", None))
        render_feedback(result, distractor, question, show_working=True)
        if is_graph_mcq and result != "correct":
            render_correct_option(question)


# =========================================================
# Scenario (multi-part)
# =========================================================

def _render_explain_part(question, part_idx, submitted_key):
    if st.button("Show Expected Answer", key=f"reveal_{question.qid}_part{part_idx}", type="primary"):
        st.session_state[submitted_key] = "revealed"
        st.rerun()


def _render_scenario(question, user_id, qualification):
    general_notes = notes_for(question)

    render_widget(question)

    if question.metadata.get("exam_style"):
        st.caption("📝 Exam-style question — linked parts across the unit, like an SQA paper. Covers: "
                   + ", ".join(question.metadata.get("covers", [])))

    if question.scenario_context:
        st.info(question.scenario_context)
    render_diagram(question)

    if question.metadata.get("main_figure") is not None:
        render_main_graph(question, key_suffix="_scenario")
        st.write("")

    for i, part in enumerate(question.parts):
        part_submitted_key = f"sub_{question.qid}_part{i}"
        part_type = part.metadata.get("type")
        is_explain = part_type == "explain"
        is_graph_mcq = part_type == "graph_mcq"
        is_classification = part_type == "classification" or is_graph_mcq

        unlocked = i == 0 or st.session_state.get(f"sub_{question.qid}_part{i - 1}")
        not_submitted = not st.session_state.get(part_submitted_key)

        # Only show a part's own notes if they add something the general notes
        # above didn't already cover — never repeat the same content twice.
        if not_submitted and unlocked and not is_explain and part_type != WRITTEN:
            extra_notes = part.notes if part.notes and part.notes != general_notes else ""
            if extra_notes:
                _render_notes(part, label="📎 Additional notes for this part")

        st.markdown(f"**Part {i + 1}:** {part.question_text}")

        if part_type == WRITTEN:
            if unlocked:
                render_written_practice(part, f"{question.qid}_part{i}", part_submitted_key, user_id,
                                        qualification)
        elif not_submitted:
            if unlocked:
                if is_explain:
                    _render_explain_part(question, i, part_submitted_key)
                elif is_classification:
                    if is_graph_mcq:
                        if part.metadata.get("main_figure") is not None:
                            render_main_graph(part, key_suffix=f"_part{i}")
                            st.write("")
                        render_option_grid(part, key_prefix=f"practice_{question.qid}_part{i}")
                    options = part.metadata.get("options", [])
                    selected = st.radio("Select your answer:", options,
                                        key=f"radio_{question.qid}_part{i}", index=None,
                                        horizontal=is_graph_mcq)
                    if st.button(f"Submit Part {i + 1}", key=f"submit_{question.qid}_part{i}", type="primary"):
                        if selected is not None:
                            st.session_state[part_submitted_key] = selected
                            result, distractor = _check_classification(selected, part)
                            st.session_state[f"result_{question.qid}_part{i}"] = (result, distractor)
                            if user_id:
                                save_practice_attempt(user_id, qualification, part.topic,
                                                      part.question_type, result == "correct")
                            st.rerun()
                        else:
                            st.warning("Please select an answer before submitting.")
                else:
                    render_scaffold(part, suffix=f"part{i}")
                    answer, unit_input = _render_answer_input(part, suffix=f"part{i}")
                    if st.button(f"Submit Part {i + 1}", key=f"submit_{question.qid}_part{i}", type="primary"):
                        if answer.strip():
                            st.session_state[part_submitted_key] = answer
                            result, distractor = check_answer(answer, part, unit_input=unit_input)
                            st.session_state[f"result_{question.qid}_part{i}"] = (result, distractor)
                            if user_id:
                                save_practice_attempt(user_id, qualification, part.topic,
                                                      part.question_type, result == "correct")
                            st.rerun()
                        else:
                            st.warning("Please enter an answer before submitting.")
        else:
            if is_explain:
                st.info(part.metadata.get("explain_text", ""))
            else:
                result, distractor = st.session_state.get(
                    f"result_{question.qid}_part{i}", ("incorrect", None))
                render_feedback(result, distractor, part, show_working=True)
                if is_graph_mcq and result != "correct":
                    render_correct_option(part, key_suffix=f"_part{i}")

        if i < len(question.parts) - 1:
            st.divider()


# =========================================================
# Public entry point
# =========================================================

def _generated_example(quiz, generate_fn, question):
    """A worked example of the same variant as the question on screen (or of
    the canonical question before one has been generated), cached per question
    so it isn't regenerated on every rerun."""
    if question is None:
        return format_example(get_canonical_question(generate_fn))
    cached = quiz.get("example")
    if cached and cached[0] == question.qid:
        return cached[1]
    example = example_for_question(generate_fn, question)
    quiz["example"] = (question.qid, example)
    return example


def clear_question_state():
    """Forget the answers and results of the question that was on screen."""
    for key in list(st.session_state.keys()):
        if key.startswith(("sub_", "result_", "ans_", "scaf_")):
            del st.session_state[key]


def render_question(question, user_id, qualification):
    """One question with its answer boxes and feedback, single or multi-part."""
    render_equation_button(question, qualification, question.qid)
    if question.is_scenario:
        _render_scenario(question, user_id, qualification)
    else:
        _render_single(question, user_id, qualification)


def render_practice(topic, question_type, qualification, generate_fn, user_id=None, example=None):
    quiz = st.session_state.quiz

    if st.button("Generate Question", type="primary"):
        q = generate_fn()
        quiz["current_question"] = q
        clear_question_state()
        st.rerun()

    question = quiz.get("current_question")

    if not example:
        example = _generated_example(quiz, generate_fn, question)
    with st.expander("💡 Example"):
        st.markdown(format_math(example))

    if not question:
        st.caption("Press **Generate Question** to begin.")
        return

    render_question(question, user_id, qualification)
