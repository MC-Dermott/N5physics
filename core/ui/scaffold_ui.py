import streamlit as st
import streamlit.components.v1 as components

from core.ui.feedback_ui import _same_unit, parse_number


def _is_correct(user_input, expected, tolerance=0.02):
    try:
        student = parse_number(user_input)
        exp = float(expected)
        if exp == 0:
            return abs(student) < 0.01
        return abs(student - exp) / abs(exp) <= tolerance
    except (ValueError, TypeError):
        return str(user_input).strip().lower() == str(expected).strip().lower()


def render_widget(question):
    widget_html = question.metadata.get("widget_html")
    if widget_html:
        height = question.metadata.get("widget_height", 520)
        with st.expander("🎬 Interactive Visualisation"):
            components.html(widget_html, height=height, scrolling=True)
    for extra in question.metadata.get("extra_widgets", []):
        with st.expander("🎬 " + extra["title"]):
            components.html(extra["html"], height=extra.get("height", 520), scrolling=True)


def render_scaffold(question, suffix=""):
    if not question.scaffold:
        return
    hints = sum(1 for step in question.scaffold if step.get("hint"))
    title = ("💡 Hint" if hints == len(question.scaffold)
             else "💡 Hint and step-by-step scaffold" if hints else "🔍 Step-by-step scaffold")
    with st.expander(title):
        number = 0
        for i, step in enumerate(question.scaffold):
            if step.get("hint"):
                st.markdown(f"💡 **Hint:** {step['prompt']}")
            else:
                number += 1
                st.markdown(f"**Step {number}:** {step['prompt']}")

            if step.get("svg"):
                st.image(step["svg"], width=320)       # e.g. an example free body diagram

            if step.get("instruction"):
                if i < len(question.scaffold) - 1:
                    st.divider()
                continue

            inp_key = f"scaf_{question.qid}_{suffix}_{i}_inp"
            unit_key = f"scaf_{question.qid}_{suffix}_{i}_unit"
            chk_key = f"scaf_{question.qid}_{suffix}_{i}_chk"
            ok_key  = f"scaf_{question.qid}_{suffix}_{i}_ok"
            unit_wrong_key = f"scaf_{question.qid}_{suffix}_{i}_unitwrong"

            step_unit = step.get("unit", "")

            if step_unit:
                col1, col2, col3 = st.columns([3, 2, 1])
                with col1:
                    user_val = st.text_input("Answer:", key=inp_key, label_visibility="visible")
                with col2:
                    user_unit = st.text_input("Units:", key=unit_key, placeholder="e.g. m/s")
                with col3:
                    st.write("")
                    st.write("")
                    if st.button("Check", key=f"scaf_{question.qid}_{suffix}_{i}_btn"):
                        st.session_state[chk_key] = True
                        num_ok = _is_correct(user_val, step["answer"])
                        unit_ok = _same_unit(user_unit, step_unit)
                        st.session_state[ok_key] = num_ok and unit_ok
                        st.session_state[unit_wrong_key] = num_ok and not unit_ok
            else:
                col1, col2 = st.columns([3, 1])
                with col1:
                    user_val = st.text_input("Answer:", key=inp_key, label_visibility="visible")
                with col2:
                    st.write("")
                    st.write("")
                    if st.button("Check", key=f"scaf_{question.qid}_{suffix}_{i}_btn"):
                        st.session_state[chk_key] = True
                        st.session_state[ok_key] = _is_correct(user_val, step["answer"])

            if st.session_state.get(chk_key):
                if st.session_state.get(ok_key):
                    st.success("✓ Correct!")
                elif st.session_state.get(unit_wrong_key):
                    st.warning(f"⚠️ Your value is correct, but the unit is wrong. Expected **{step_unit}**.")
                else:
                    st.error("✗ Not quite — check your working and try again.")

            if i < len(question.scaffold) - 1:
                st.divider()
