"""How often explain / describe / justify questions have appeared in real SQA exam papers, by topic.

Generated from Physics/Explain question stats/explain_question_stats.json (2026-12-10; Higher 2015-2026, N5 2014-2026,
no 2021 diet, specimens excluded). core = explain + justify + describe parts in Section 2; open_ended = "comment" questions.
Key: (qualification, unit, topic).
"""

EXPLAIN_STATS = {
    ('Higher', 'Waves', 'Interference'): {"core": 17, "explain": 13, "justify": 4, "describe": 0, "papers_with": 10, "papers": 11, "last5": 6, "open_ended": 0},
    ('Higher', 'Our Dynamic Universe (Part 2)', 'The Expanding Universe'): {"core": 14, "explain": 9, "justify": 4, "describe": 1, "papers_with": 9, "papers": 11, "last5": 9, "open_ended": 3},
    ('Higher', 'Waves', 'The Photoelectric Effect'): {"core": 11, "explain": 5, "justify": 6, "describe": 0, "papers_with": 7, "papers": 11, "last5": 8, "open_ended": 2},
    ('Higher', 'Electricity', 'Electrical Sources and Internal Resistance'): {"core": 9, "explain": 3, "justify": 4, "describe": 2, "papers_with": 7, "papers": 11, "last5": 4, "open_ended": 0},
    ('Higher', 'Electricity', 'Semiconductors and p-n Junctions'): {"core": 9, "explain": 9, "justify": 0, "describe": 0, "papers_with": 8, "papers": 11, "last5": 4, "open_ended": 1},
    ('Higher', 'Particles', 'Forces on Charged Particles'): {"core": 7, "explain": 5, "justify": 2, "describe": 0, "papers_with": 6, "papers": 11, "last5": 4, "open_ended": 0},
    ('Higher', 'Waves', 'Refraction of Light'): {"core": 6, "explain": 2, "justify": 3, "describe": 1, "papers_with": 6, "papers": 11, "last5": 2, "open_ended": 1},
    ('Higher', 'Waves', 'Spectra'): {"core": 6, "explain": 6, "justify": 0, "describe": 0, "papers_with": 5, "papers": 11, "last5": 5, "open_ended": 2},
    ('Higher', 'Electricity', 'Capacitors'): {"core": 6, "explain": 2, "justify": 3, "describe": 1, "papers_with": 6, "papers": 11, "last5": 3, "open_ended": 0},
    ('Higher', 'Our Dynamic Universe (Part 1)', 'Momentum and Impulse'): {"core": 5, "explain": 5, "justify": 0, "describe": 0, "papers_with": 4, "papers": 11, "last5": 2, "open_ended": 3},
    ('Higher', 'Our Dynamic Universe (Part 2)', 'Projectile Motion'): {"core": 5, "explain": 2, "justify": 3, "describe": 0, "papers_with": 5, "papers": 11, "last5": 2, "open_ended": 2},
    ('Higher', 'Our Dynamic Universe (Part 2)', 'Special Relativity'): {"core": 5, "explain": 2, "justify": 3, "describe": 0, "papers_with": 4, "papers": 11, "last5": 3, "open_ended": 0},
    ('Higher', 'Waves', 'Inverse Square Law'): {"core": 5, "explain": 2, "justify": 1, "describe": 2, "papers_with": 4, "papers": 11, "last5": 3, "open_ended": 0},
    ('Higher', 'Particles', 'Nuclear Reactions'): {"core": 4, "explain": 4, "justify": 0, "describe": 0, "papers_with": 3, "papers": 11, "last5": 1, "open_ended": 0},
    ('Higher', 'Particles', 'Standard Model'): {"core": 4, "explain": 4, "justify": 0, "describe": 0, "papers_with": 3, "papers": 11, "last5": 1, "open_ended": 2},
    ('Higher', 'Skills', 'Uncertainties and experimental skills'): {"core": 4, "explain": 2, "justify": 1, "describe": 1, "papers_with": 4, "papers": 11, "last5": 2, "open_ended": 0},
    ('Higher', 'Our Dynamic Universe (Part 1)', 'Components of Vectors'): {"core": 3, "explain": 1, "justify": 2, "describe": 0, "papers_with": 3, "papers": 11, "last5": 1, "open_ended": 0},
    ('Higher', 'Our Dynamic Universe (Part 1)', 'Towing'): {"core": 3, "explain": 1, "justify": 2, "describe": 0, "papers_with": 3, "papers": 11, "last5": 1, "open_ended": 0},
    ('Higher', 'Our Dynamic Universe (Part 1)', 'Equations of Motion'): {"core": 2, "explain": 0, "justify": 1, "describe": 1, "papers_with": 1, "papers": 11, "last5": 2, "open_ended": 0},
    ('Higher', 'Our Dynamic Universe (Part 2)', 'Gravitation'): {"core": 2, "explain": 0, "justify": 2, "describe": 0, "papers_with": 2, "papers": 11, "last5": 1, "open_ended": 0},
    ('Higher', 'Electricity', 'Current, Potential Difference, Power and Resistance'): {"core": 1, "explain": 1, "justify": 0, "describe": 0, "papers_with": 1, "papers": 11, "last5": 0, "open_ended": 2},
    ('Higher', 'Electricity', 'Monitoring and Measuring AC'): {"core": 1, "explain": 0, "justify": 1, "describe": 0, "papers_with": 1, "papers": 11, "last5": 1, "open_ended": 0},
    ('Higher', 'Our Dynamic Universe (Part 1)', 'Energy, Work and Power'): {"core": 0, "explain": 0, "justify": 0, "describe": 0, "papers_with": 0, "papers": 11, "last5": 0, "open_ended": 1},
    ('National 5', 'Radiation', 'Half-Life, Fission and Fusion'): {"core": 13, "explain": 8, "justify": 2, "describe": 3, "papers_with": 10, "papers": 12, "last5": 6, "open_ended": 1},
    ('National 5', 'Space', 'Space Exploration'): {"core": 13, "explain": 7, "justify": 5, "describe": 1, "papers_with": 6, "papers": 12, "last5": 10, "open_ended": 6},
    ('National 5', 'Properties', 'Gas Laws'): {"core": 12, "explain": 9, "justify": 1, "describe": 2, "papers_with": 9, "papers": 12, "last5": 6, "open_ended": 0},
    ('National 5', 'Electricity', 'Transistor Switches'): {"core": 11, "explain": 8, "justify": 2, "describe": 1, "papers_with": 7, "papers": 12, "last5": 6, "open_ended": 0},
    ('National 5', 'Electricity', 'Circuit Rules'): {"core": 9, "explain": 0, "justify": 9, "describe": 0, "papers_with": 6, "papers": 12, "last5": 3, "open_ended": 0},
    ('National 5', 'Dynamics', 'Forces'): {"core": 8, "explain": 4, "justify": 1, "describe": 3, "papers_with": 6, "papers": 12, "last5": 3, "open_ended": 4},
    ('National 5', 'Radiation', 'Nuclear Radiation and Dosimetry'): {"core": 8, "explain": 6, "justify": 2, "describe": 0, "papers_with": 7, "papers": 12, "last5": 4, "open_ended": 2},
    ('National 5', 'Electricity', 'Electrical Power'): {"core": 7, "explain": 4, "justify": 2, "describe": 1, "papers_with": 6, "papers": 12, "last5": 4, "open_ended": 1},
    ('National 5', 'Properties', 'Heat'): {"core": 7, "explain": 5, "justify": 1, "describe": 1, "papers_with": 6, "papers": 12, "last5": 3, "open_ended": 1},
    ('National 5', 'Dynamics', 'Energy'): {"core": 5, "explain": 4, "justify": 0, "describe": 1, "papers_with": 5, "papers": 12, "last5": 1, "open_ended": 1},
    ('National 5', 'Electricity', 'Charge Carriers'): {"core": 5, "explain": 5, "justify": 0, "describe": 0, "papers_with": 5, "papers": 12, "last5": 3, "open_ended": 1},
    ('National 5', 'Waves', 'Refraction of Light'): {"core": 5, "explain": 2, "justify": 3, "describe": 0, "papers_with": 5, "papers": 12, "last5": 3, "open_ended": 1},
    ('National 5', 'Waves', 'Wave Parameters and Behaviours'): {"core": 5, "explain": 3, "justify": 2, "describe": 0, "papers_with": 5, "papers": 12, "last5": 2, "open_ended": 3},
    ('National 5', 'Dynamics', 'Projectile Motion'): {"core": 3, "explain": 1, "justify": 2, "describe": 0, "papers_with": 3, "papers": 12, "last5": 2, "open_ended": 0},
    ('National 5', 'Electricity', "Ohm's Law"): {"core": 3, "explain": 0, "justify": 1, "describe": 2, "papers_with": 3, "papers": 12, "last5": 2, "open_ended": 0},
    ('National 5', 'Space', 'Cosmology'): {"core": 3, "explain": 3, "justify": 0, "describe": 0, "papers_with": 2, "papers": 12, "last5": 2, "open_ended": 1},
    ('National 5', 'Dynamics', 'Acceleration'): {"core": 2, "explain": 1, "justify": 1, "describe": 0, "papers_with": 1, "papers": 12, "last5": 0, "open_ended": 0},
    ('National 5', 'Dynamics', 'Distance and Displacement'): {"core": 2, "explain": 2, "justify": 0, "describe": 0, "papers_with": 2, "papers": 12, "last5": 1, "open_ended": 0},
    ('National 5', 'Dynamics', 'Velocity-Time Graphs'): {"core": 2, "explain": 0, "justify": 0, "describe": 2, "papers_with": 2, "papers": 12, "last5": 1, "open_ended": 0},
    ('National 5', 'Skills', 'Uncertainties and experimental skills'): {"core": 2, "explain": 0, "justify": 0, "describe": 2, "papers_with": 2, "papers": 12, "last5": 1, "open_ended": 0},
    ('National 5', 'Waves', 'Electromagnetic Spectrum'): {"core": 1, "explain": 0, "justify": 1, "describe": 0, "papers_with": 1, "papers": 12, "last5": 1, "open_ended": 1},
}

_ALIASES = {
    ("Higher", "Our Dynamic Universe (Part 1)", "Graphs of Motion"): ("Higher", "Our Dynamic Universe (Part 1)", "Equations of Motion"),
    # N5 app topics that the exam statistics count under one course topic
    ("National 5", "Radiation", "Half-Life"): ("National 5", "Radiation", "Half-Life, Fission and Fusion"),
    ("National 5", "Electricity", "Power and Fuses"): ("National 5", "Electricity", "Electrical Power"),
    ("National 5", "Electricity", "Resistance of a Wire"): ("National 5", "Electricity", "Ohm's Law"),
}

def explain_stats_caption(qualification, unit, topic):
    """One line for pupils/teachers on how often this topic is asked as an explain-type question, or "" if unknown."""
    key = (qualification, unit, topic)
    s = EXPLAIN_STATS.get(key) or EXPLAIN_STATS.get(_ALIASES.get(key))
    if not s:
        return ""
    if not s["core"]:
        return f"Not asked as an explain, describe or justify question in the last {s['papers']} exam papers."
    return (f"Asked as an explain, describe or justify question {s['core']} time{'s' if s['core'] != 1 else ''} in the last "
            f"{s['papers']} exam papers (in {s['papers_with']} of them; {s['last5']} in the most recent 5).")
