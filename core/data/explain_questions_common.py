"""The shape of one explain question, shared by the explain question banks."""


def _q(source, context, question, points, avoid=None, gate=False, image=None):
    """points: one string per mark. gate: SQA's "look for this statement first" rule — if the first point
    is missing or wrong, no marks are given. avoid: wording the marking instructions reject.
    image: optional path, relative to core/data/explain_assets/, of the diagram, graph or table the paper prints."""
    return {"source": source, "context": context, "question": question, "points": points,
            "avoid": avoid, "gate": gate, "image": image}


from pathlib import Path  # noqa: E402

EXPLAIN_ASSETS = Path(__file__).parent / "explain_assets"


def show_question_image(st, q):
    """Show the figure a question refers to, if it has one."""
    if q.get("image"):
        st.image(str(EXPLAIN_ASSETS / q["image"]), width=520)
