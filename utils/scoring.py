"""Test scores in marks: an automatically marked question or part is worth 1, a self-marked explain
question as many marks as its mark scheme has."""
from utils.written import is_written, marks_for


def item_marks(result_type, distractor, question):
    """(marks awarded, marks available) for one feedback entry."""
    if is_written(question):
        return (distractor or {}).get("awarded", 0), marks_for(question)
    return int(result_type == "correct"), 1


def score_of(test):
    got = [item_marks(*entry) for entry in test["feedback"]]
    return sum(a for a, _ in got), sum(b for _, b in got)
