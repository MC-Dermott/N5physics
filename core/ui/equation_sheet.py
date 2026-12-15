"""Relationships sheet pop-up, opened by a button at the top right of every calculation.

N5 (and N4) and Higher show the pages of SQA's own specimen relationships sheet, Advanced Higher its sheet, and S3 a
sheet laid out the same way from the S3 relationships sheet. Pages are images in core/data/sheets/.
"""
from pathlib import Path

import streamlit as st

from core.ui.feedback_ui import is_calculation

_DIR = Path(__file__).resolve().parent.parent / "data" / "sheets"

_SHEETS = {
    "S3": ("S3 relationships sheet", ["s3_1.png"]),
    "National 4": ("Relationships sheet (National 5)", ["n5_1.png", "n5_2.png"]),
    "National 5": ("Relationships sheet", ["n5_1.png", "n5_2.png"]),
    "Higher": ("Relationships sheet", ["higher_1.png", "higher_2.png"]),
    "Crash Higher": ("Relationships sheet", ["higher_1.png", "higher_2.png"]),
    "Advanced Higher": ("Relationships sheet", ["ah_1.png", "ah_2.png"]),
}


def has_calculation(question):
    """True if the question, or any part of it, asks for a number with a unit."""
    parts = question.parts if getattr(question, "is_scenario", False) else [question]
    return any(is_calculation(p) and getattr(p, "unit", None) for p in parts)


@st.dialog("Equations", width="large")
def _show(qualification):
    title, pages = _SHEETS.get(qualification, _SHEETS["National 5"])
    st.caption(title + " (as in the SQA exam)" if qualification != "S3" else title)
    for name in pages:
        st.image(str(_DIR / name), width="stretch")


def render_equation_button(question, qualification, key):
    """A small 'Equations' button, right-aligned above a calculation; no-op for other questions."""
    if not has_calculation(question):
        return
    _, right = st.columns([5, 2])
    with right:
        if st.button("📐 Equation sheet", key=f"eqsheet_{key}", width="stretch",
                     help="Open the relationships sheet"):
            _show(qualification or st.session_state.get("qualification", "National 5"))
