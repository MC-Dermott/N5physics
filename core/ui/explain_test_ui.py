"""Explain Test: a short test of real SQA explain / describe / justify questions. Pupils write every answer, then
mark them against the marking points. Can be limited to the topics the papers ask most often (core/data/explain_tags.py)."""
import random

import streamlit as st
from core.data.explain_questions_common import show_question_image

from core.data.explain_questions import explain_score, get_explain_questions
from core.data.explain_tags import frequency, is_common, tag_for
from core.db.tracker import save_test_question_attempt, save_test_result
from core.engine.question_factory import get_question_types, get_topics

EXPLAIN_TEST = "Explain Test"
_STATE = "explain_test"
_MAX_Q = 10


def reset_explain_test():
    for k in [k for k in st.session_state if k == _STATE or str(k).startswith("et_")]:
        st.session_state.pop(k, None)


def has_explain_bank(qualification):
    return any(get_explain_questions(qualification, u, t) for u in get_topics(qualification)
               for t in get_question_types(qualification, u))


def _pool(qualification, units, common_only):
    pool = {}
    for u in units:
        for t in get_question_types(qualification, u):
            qs = get_explain_questions(qualification, u, t)
            if qs and (not common_only or is_common(qualification, u, t)):
                pool[(u, t)] = qs
    return pool


def _draw(qualification, pool, n, favour_common):
    """Spread the questions over as many topics as possible: topics in random order (optionally biased to the
    ones asked most often), one question from each, then round again."""
    keys = list(pool)
    if favour_common:
        keys.sort(key=lambda k: random.random() ** (1 / (frequency(qualification, *k) + 1)), reverse=True)
    else:
        random.shuffle(keys)
    left = {k: random.sample(pool[k], len(pool[k])) for k in keys}
    picked = []
    while len(picked) < n and any(left.values()):
        for k in keys:
            if left[k] and len(picked) < n:
                picked.append((k[0], k[1], left[k].pop()))
    return picked


def render_explain_test(unit, qualification, user_id=None):
    st.subheader("Explain Test")
    state = st.session_state.get(_STATE)
    if not state:
        _start_screen(unit, qualification)
    elif state["phase"] == "answer":
        _answer_screen(state, qualification)
    elif state["phase"] == "mark":
        _mark_screen(state, qualification, user_id)
    else:
        _summary_screen(state, qualification, user_id)


def _start_screen(unit, qualification):
    st.markdown("Real SQA **explain, describe and justify** questions. Write an answer to each one, then mark your own "
                "against the marking points at the end.")
    scope = st.radio("Questions from", [f"This unit ({unit})", "The whole course"], horizontal=True, key="et_scope")
    units = [unit] if scope.startswith("This unit") else get_topics(qualification)
    has_stats = any(frequency(qualification, u, t) for u in units for t in get_question_types(qualification, u))
    common_only = False
    if has_stats:
        common_only = st.radio("Topics", ["All topics", "Only the most commonly asked topics 🔥⭐"], key="et_common",
                               help="Topics that have come up most often as explain, describe or justify questions in "
                                    "past exam papers.").startswith("Only")
    pool = _pool(qualification, units, common_only)
    total = sum(len(v) for v in pool.values())
    if not pool:
        st.info("No explain questions here yet." + (" Try 'All topics'." if common_only else ""))
        return
    if common_only:
        st.caption("Topics included: " + ", ".join(f"{t} ({tag_for(qualification, u, t).split(' ', 1)[0]})"
                                                   for (u, t) in pool))
    n_max = min(_MAX_Q, total)
    n = st.slider("Number of questions", 1, n_max, min(5, n_max), key="et_n") if n_max > 1 else 1
    favour = False
    if has_stats and not common_only and len(pool) > 1:
        favour = st.checkbox("Favour topics that come up most often", key="et_favour")
    st.caption(f"{total} questions available from {len(pool)} topic{'s' if len(pool) != 1 else ''}.")
    if st.button("Start test", type="primary"):
        qs = _draw(qualification, pool, n, favour)
        st.session_state[_STATE] = {"qs": qs, "i": 0, "phase": "answer", "saved": False, "marks": None,
                                    "answers": {}, "ticks": {},
                                    "label": unit if scope.startswith("This unit") else "Whole course"}
        st.rerun()


def _answer_screen(state, qualification):
    qs, i = state["qs"], state["i"]
    u, t, q = qs[i]
    st.progress((i) / len(qs), text=f"Question {i + 1} of {len(qs)}")
    tag = tag_for(qualification, u, t)
    st.caption(f"{t}" + (f"  ·  {tag}" if tag else ""))
    st.info(q["context"])
    show_question_image(st, q)
    marks = len(q["points"])
    st.markdown(f"**{q['question']}** ({marks} mark{'s' if marks != 1 else ''})")
    text = st.text_area("Your answer:", value=state["answers"].get(i, ""), key=f"et_ans_{i}", height=140)
    state["answers"][i] = text      # Streamlit forgets a widget's value once it leaves the screen, so keep our own copy
    left, mid, right = st.columns([1, 1, 3])
    if left.button("← Back", disabled=i == 0, key=f"et_back_{i}"):
        state["i"] -= 1
        st.rerun()
    if i < len(qs) - 1:
        if mid.button("Next →", type="primary", key=f"et_next_{i}"):
            state["i"] += 1
            st.rerun()
    elif right.button("Finish and mark my answers", type="primary", key="et_finish"):
        state["phase"] = "mark"
        st.rerun()


def _mark_screen(state, qualification, user_id):
    st.markdown("**Mark your answers.** Tick each point your answer includes (one mark each).")
    results, ticks = [], {}
    for i, (u, t, q) in enumerate(state["qs"]):
        answer = state["answers"].get(i, "").strip()
        marks = len(q["points"])
        with st.container(border=True):
            st.markdown(f"**{i + 1}. {q['question']}** ({marks} mark{'s' if marks != 1 else ''})")
            st.caption(f"{t}  ·  {q['source']}")
            st.markdown("Your answer:")
            st.write(answer or "*No answer written.*")
            if q["gate"]:
                st.caption("The first point must be correct, or no marks are awarded.")
            ticked = [st.checkbox(p, key=f"et_tick_{i}_{j}", disabled=not answer) for j, p in enumerate(q["points"])]
            if q["avoid"]:
                st.warning(f"Marking instructions: {q['avoid']}")
        results.append(explain_score(q, ticked) if answer else 0)
        ticks[i] = ticked if answer else [False] * marks
    if st.button("Finish test", type="primary", key="et_done"):
        state["marks"] = results
        state["ticks"] = ticks
        state["phase"] = "done"
        st.rerun()


def _summary_screen(state, qualification, uid):
    marks = state["marks"]
    out_of = [len(q["points"]) for _, _, q in state["qs"]]
    if uid and not state["saved"]:
        save_test_result(uid, qualification, state["label"], EXPLAIN_TEST, sum(marks), sum(out_of))
        for (u, t, q), m, o in zip(state["qs"], marks, out_of):
            save_test_question_attempt(uid, qualification, u, t, m == o, marks=m, out_of=o)
        state["saved"] = True
    pct = round(100 * sum(marks) / sum(out_of))
    st.success(f"You scored {sum(marks)} / {sum(out_of)} ({pct}%)")
    if not uid:
        st.caption("Log in to have your results saved.")
    for i, ((u, t, q), m, o) in enumerate(zip(state["qs"], marks, out_of)):
        tag = tag_for(qualification, u, t)
        with st.expander(f"{i + 1}. {t}{'  ·  ' + tag if tag else ''}  —  {m}/{o}", expanded=m < o):
            st.markdown(f"**{q['question']}**  \n*{q['source']}*")
            for j, p in enumerate(q["points"]):
                got = state["ticks"][i][j]
                st.markdown(f"{'✅' if got else '❌'} {p}")
    if st.button("Start a new test", type="primary"):
        reset_explain_test()
        st.rerun()
