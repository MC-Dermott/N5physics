"""Frequency tags for explain topics, from the real-paper counts in explain_stats.py.

very  = 9+ explain/describe/justify parts across the papers analysed
often = 6-8
Only topics that actually have explain questions in the app are tagged (see tag_for).
"""
from core.data.explain_stats import EXPLAIN_STATS, _ALIASES

VERY, OFTEN = 9, 6
LABELS = {"very": "🔥 Very often asked", "often": "⭐ Often asked"}


def _stats(qualification, unit, topic):
    key = (qualification, unit, topic)
    return EXPLAIN_STATS.get(key) or EXPLAIN_STATS.get(_ALIASES.get(key))


def frequency(qualification, unit, topic):
    """Number of explain/describe/justify parts in the real papers (0 if none or unknown)."""
    s = _stats(qualification, unit, topic)
    return s["core"] if s else 0


def tier(qualification, unit, topic):
    n = frequency(qualification, unit, topic)
    return "very" if n >= VERY else "often" if n >= OFTEN else None


def tag_for(qualification, unit, topic):
    """Label such as '🔥 Very often asked', or '' when the topic is not a frequent one or has no explain questions."""
    from core.data.explain_questions import get_explain_questions
    t = tier(qualification, unit, topic)
    return LABELS[t] if t and get_explain_questions(qualification, unit, topic) else ""


def is_common(qualification, unit, topic):
    return bool(tag_for(qualification, unit, topic))


def labelled(qualification, unit):
    """format_func for a topic picker: 'Interference  ·  🔥 Very often asked'."""
    def fmt(topic):
        tag = tag_for(qualification, unit, topic)
        return f"{topic}  ·  {tag}" if tag else topic
    return fmt
