"""Explain questions as written answers the pupil marks themselves.

Generators build explain questions as multiple choice: the right option is the model answer and the wrong
ones are the usual errors. as_written() turns those into a typed answer with a mark scheme: one mark for
each idea in the model answer (or the "points" the generator gives), with the wrong options listed as
errors to watch for.
"""
import re

WRITTEN = "written"
MAX_MARKS = 3

_ASKS_FOR_A_REASON = re.compile(r"\bexplain|\bwhy\b|\bjustify|\bhow do(?:es)? .*\bshow\b", re.IGNORECASE)
_ASKS_WHAT_CHANGES = re.compile(r"\bhow\b|what happens|\beffect\b|\bdescribe\b|\bcompare|\bsuggest", re.IGNORECASE)
_ASKS_HOW_IT_HAPPENS = re.compile(r"how (?:is|are) .*\b(?:formed|produced|identified)\b|by calculation, whether", re.IGNORECASE)
_ASKS_FOR_A_VERDICT = re.compile(r"what is (?:observed|detected|seen)|what does .* show|which metal", re.IGNORECASE)
_GIVES_A_REASON = re.compile(r"\bbecause\b|\bsince\b|, so\b|; | — |\bas the\b", re.IGNORECASE)
_CLAUSE_BREAK = re.compile(r";\s+|,?\s+because\s+|,?\s+since\s+|,\s+so\s+|\s+—\s+|(?<=[a-z0-9\)])\.\s+(?=[A-Z])|:\s+")


def is_explain(question, sub_type=""):
    kind = question.metadata.get("type")
    if kind == "explain":
        return True
    if kind != "classification" or question.question_type == "Definitions":
        return False
    text, answer = question.question_text, str(question.correct_answer)
    if "$" in answer or len(answer) < 15:                # rearranging, or a one-word choice
        return False
    if _ASKS_HOW_IT_HAPPENS.search(text):
        return len(answer) >= 25
    if _ASKS_FOR_A_VERDICT.search(text):
        return len(answer) >= 40 and bool(_GIVES_A_REASON.search(answer) or ": " in answer)
    if _ASKS_FOR_A_REASON.search(text) or "explain" in f"{sub_type} {question.question_type}".lower():
        return len(answer) >= 25
    return bool(_ASKS_WHAT_CHANGES.search(text) and len(answer) >= 40 and _GIVES_A_REASON.search(answer))


def marking_points(answer):
    """The model answer split into its separate ideas, one mark each."""
    parts = [p.strip(" .,") for p in _CLAUSE_BREAK.split(str(answer).strip())]
    points = []
    for part in (p for p in parts if p):
        if points and (len(part) < 12 or len(points) == MAX_MARKS):
            points[-1] += f"; {part}"
        else:
            points.append(part)
    return [p[0].upper() + p[1:] + "." for p in points]


def as_written(question, sub_type=""):
    """Convert an explain question (or the explain parts of a scenario) in place."""
    if question.is_scenario:
        for part in question.parts:
            as_written(part, sub_type)
        return question
    if not is_explain(question, sub_type):
        return question
    meta = question.metadata
    if meta.get("type") == "explain":
        model = meta.get("explain_text", "")
        question.correct_answer = model
    else:
        model = str(question.correct_answer)
    errors = [f"{d['value']} — {d['mistake']}" if d.get("mistake") else str(d["value"]) for d in question.distractors]
    meta.update(type=WRITTEN, points=meta.get("points") or marking_points(model), errors=errors)
    meta.pop("options", None)
    return question


def is_written(question):
    return question.metadata.get("type") == WRITTEN


def marks_for(question):
    return len(question.metadata["points"]) if is_written(question) else 1
