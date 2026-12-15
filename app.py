import streamlit as st

from topics.exam_style.base import EXAM_STYLE

from core.engine.session_manager import initialise_session, reset_test, reset_assessment, reset_past_paper_quiz
from core.engine.question_factory import (
    generate_question, get_topics, get_question_types, get_sub_types, make_test_generator,
    is_exam_style_test, test_length, make_multi_test_generator, multi_test_length, QUAL_REGISTRY,
    get_topic_exams, make_topic_exam_generator,
)
from core.engine.units import current_unit
from core.ui.auth_ui import render_auth, render_change_password
from core.auth.auth import login_as_admin
from core.ui.practice_ui import render_practice
from core.ui.mixed_practice_ui import render_mixed_practice, MIXED_PRACTICE
from core.ui.test_ui import render_test
from core.ui.assessment_ui import render_assessment
from core.ui.unit_assessment_ui import render_unit_assessment, UNIT_ASSESSMENT
from core.ui.past_paper_ui import render_past_papers
from core.ui.past_paper_quiz_ui import render_past_paper_quiz
from core.ui.reports_ui import render_teacher_report
from core.ui.assignments_ui import render_my_assignments, render_assignment_runner, render_teacher_assignments
from core.db.assignments import outstanding_count
from core.ui.student_dashboard_ui import render_student_dashboard
from core.ui.revision_guide_ui import render_revision_guide
from core.data.backgrounds import get_background_videos
from core.data.explain_questions import get_explain_questions
from core.ui.explain_ui import render_explain
from core.ui.explain_test_ui import render_explain_test, reset_explain_test, has_explain_bank, EXPLAIN_TEST
from core.data.explain_tags import labelled
from core.data.examples import get_examples, get_canonical_question, notes_for, format_example
from utils.notes import format_math

st.set_page_config(page_title="Physics Practice", layout="centered")

initialise_session()

from core.ui.pen_ui import render_pen
render_pen()


def _do_logout():
    for key in ["user", "qualification", "last_qualification",
                "last_topic", "last_question_type", "show_change_password",
                "show_dashboard", "show_student_dashboard", "show_assignments", "show_revision_guide", "revision_goto",
                "show_teacher_assignments", "active_assignment"]:
        st.session_state.pop(key, None)
    reset_test()
    reset_assessment()
    reset_past_paper_quiz()
    st.session_state.quiz = {"current_question": None}


def _auth_button():
    user = st.session_state.get("user")
    if user:
        st.caption(f"**{user['username']}**")
        if st.button("Log out", key="logout_corner"):
            _do_logout()
            st.rerun()
        if st.button("Change password", key="change_pw_corner"):
            st.session_state.show_change_password = True
            st.rerun()


user = st.session_state.get("user")

# ── Admin bypass: visiting the app with ?admin_key=<ADMIN_KEY secret> in the URL
# logs you straight in as the configured admin account, skipping the login form.

if not user:
    admin_key = st.query_params.get("admin_key")
    if admin_key:
        admin_user = login_as_admin(admin_key)
        # Strip the key from the address bar so it doesn't linger in browser history.
        del st.query_params["admin_key"]
        if admin_user:
            st.session_state.user = admin_user
            user = admin_user

# ── Login gate ────────────────────────────────────────────────────────────────

if not user:
    render_auth()
    st.stop()

# ── Deep links: ?level=S3&unit=Waves&topic=Diffraction&style=Waves+After+a+Gap opens that practice
# question (used by the learning outcomes lists). The parameters survive the login form.

if "level" in st.query_params:
    _level = st.query_params.get("level")
    if _level in QUAL_REGISTRY:
        for _flag in ("show_change_password", "show_dashboard", "show_student_dashboard", "show_revision_guide",
                      "show_assignments", "show_teacher_assignments"):
            st.session_state.pop(_flag, None)
        st.session_state.qualification = _level
        st.session_state.revision_goto = {"unit": st.query_params.get("unit", ""),
                                          "question_type": st.query_params.get("topic", ""),
                                          "sub_type": st.query_params.get("style")}
    st.query_params.clear()

# ── Change password page ──────────────────────────────────────────────────────

if st.session_state.get("show_change_password"):
    if st.button("← Back"):
        st.session_state.pop("show_change_password", None)
        st.rerun()
    render_change_password(user)
    st.stop()

# ── Teacher dashboard page ────────────────────────────────────────────────────

if st.session_state.get("show_dashboard"):
    st.title("Physics Practice")
    col_back, col_corner = st.columns([5, 1])
    with col_back:
        if st.button("← Back"):
            st.session_state.pop("show_dashboard", None)
            st.rerun()
    with col_corner:
        _auth_button()
    render_teacher_report(st.session_state.get("qualification", "National 5"))
    st.stop()

# ── Student progress page ─────────────────────────────────────────────────────

if st.session_state.get("show_student_dashboard"):
    st.title("Physics Practice")
    col_back, col_corner = st.columns([5, 1])
    with col_back:
        if st.button("← Back"):
            st.session_state.pop("show_student_dashboard", None)
            st.rerun()
    with col_corner:
        _auth_button()
    render_student_dashboard(user)
    st.stop()

# ── Revision guide page ───────────────────────────────────────────────────────

if st.session_state.get("show_revision_guide"):
    st.title("Physics Practice")
    col_back, col_corner = st.columns([5, 1])
    with col_back:
        if st.button("← Back"):
            st.session_state.pop("show_revision_guide", None)
            st.rerun()
    with col_corner:
        _auth_button()
    render_revision_guide(user)
    st.stop()

# ── Assignments pages ─────────────────────────────────────────────────────────

if st.session_state.get("show_assignments") or st.session_state.get("show_teacher_assignments"):
    st.title("Physics Practice")
    col_back, col_corner = st.columns([5, 1])
    with col_back:
        if st.button("← Back"):
            for key in ("show_assignments", "show_teacher_assignments", "active_assignment"):
                st.session_state.pop(key, None)
            reset_test()
            st.rerun()
    with col_corner:
        _auth_button()
    if st.session_state.get("show_teacher_assignments"):
        render_teacher_assignments(user)
    elif st.session_state.get("active_assignment"):
        render_assignment_runner(user)
    else:
        render_my_assignments(user)
    st.stop()

# ── Homepage: level selection ─────────────────────────────────────────────────

if "qualification" not in st.session_state:
    st.title("Physics Practice")
    col_title, col_corner = st.columns([5, 1])
    with col_corner:
        _auth_button()

    if user and user.get("role") == "teacher":
        if st.button("📊 Teacher Dashboard", use_container_width=True):
            st.session_state.show_dashboard = True
            st.rerun()
        if st.button("📝 Set & Track Assignments", use_container_width=True):
            st.session_state.show_teacher_assignments = True
            st.rerun()
        st.write("")

    if user and user.get("role") != "teacher":
        todo = outstanding_count(user)
        if st.button("📝 My Assignments" + (f" ({todo} to do)" if todo else ""), use_container_width=True,
                     type="primary" if todo else "secondary"):
            st.session_state.show_assignments = True
            st.rerun()
        st.write("")

    if user and user.get("role") != "teacher":
        if st.button("🧭 My Revision Guide", use_container_width=True):
            st.session_state.show_revision_guide = True
            st.rerun()
        st.write("")

    if user:
        if st.button("📈 My Progress", use_container_width=True):
            st.session_state.show_student_dashboard = True
            st.rerun()
        st.write("")

    st.write("Choose your level to get started.")
    st.write("")

    col0, col1, col2, col3, col4, col5 = st.columns(6)
    with col0:
        if st.button("S3", use_container_width=True):
            st.session_state.qualification = "S3"
            st.rerun()
    with col1:
        if st.button("National 4", use_container_width=True):
            st.session_state.qualification = "National 4"
            st.rerun()
    with col2:
        if st.button("National 5", use_container_width=True):
            st.session_state.qualification = "National 5"
            st.rerun()
    with col3:
        if st.button("Higher", use_container_width=True):
            st.session_state.qualification = "Higher"
            st.rerun()
    with col4:
        if st.button("Advanced Higher", use_container_width=True):
            st.session_state.qualification = "Advanced Higher"
            st.rerun()
    with col5:
        if st.button("Crash Higher", use_container_width=True):
            st.session_state.qualification = "Crash Higher"
            st.rerun()
    st.stop()

# ── Main page ─────────────────────────────────────────────────────────────────

qualification = st.session_state.qualification

st.title("Physics Practice")

col_info, col_corner = st.columns([5, 1])
with col_info:
    label = f"Level: **{qualification}**"
    if user:
        label += f" | **{user['username']}**"
    st.caption(label)
with col_corner:
    _auth_button()

if st.button("← Change Level"):
    st.session_state.pop("qualification", None)
    reset_test()
    reset_assessment()
    reset_past_paper_quiz()
    st.session_state.quiz = {"current_question": None}
    st.rerun()

# Reset state when level changes
if st.session_state.get("last_qualification") != qualification:
    st.session_state.last_qualification = qualification
    reset_test()
    reset_assessment()
    reset_past_paper_quiz()
    st.session_state.quiz = {"current_question": None}

st.divider()

# ── Mode, topic, question type ────────────────────────────────────────────────

if qualification == "National 4":
    mode_options = ["Practice", MIXED_PRACTICE, "Test", "Practice Assessment"]
elif qualification in ("National 5", "Higher"):
    mode_options = ["Practice", MIXED_PRACTICE, "Test", UNIT_ASSESSMENT, "Past Paper Questions", "Past Paper Quiz"]
elif qualification == "Advanced Higher":
    mode_options = ["Practice", MIXED_PRACTICE, "Test", UNIT_ASSESSMENT, "Past Paper Questions"]     # AH papers have no multiple choice
else:
    mode_options = ["Practice", MIXED_PRACTICE, "Test", "Past Paper Questions"]

if qualification in ("National 5", "Higher", "Advanced Higher") and has_explain_bank(qualification):
    mode_options.insert(mode_options.index("Test") + 1, EXPLAIN_TEST)

goto = st.session_state.pop("revision_goto", None)      # set by the Revision Guide's "Practise" buttons
if goto:      # a guide made before a unit was split still has the old unit name
    goto["unit"] = current_unit(QUAL_REGISTRY, qualification, goto["unit"], goto["question_type"])
if goto and goto["unit"] in get_topics(qualification):
    st.session_state.pop(f"qset_{qualification}_{goto['unit']}_{goto['question_type']}", None)
    st.session_state[f"mode_{qualification}"] = "Practice"
    st.session_state[f"unit_{qualification}"] = goto["unit"]
    st.session_state[f"qtype_{qualification}_{goto['unit']}"] = goto["question_type"]
    if goto.get("sub_type") in (get_sub_types(qualification, goto["unit"], goto["question_type"]) or []):
        st.session_state[f"style_{qualification}_{goto['unit']}_{goto['question_type']}"] = goto["sub_type"]
mode = st.radio("Mode", mode_options, horizontal=True, key=f"mode_{qualification}")

if st.session_state.get("mode") != mode:
    st.session_state.mode = mode
    reset_test()
    reset_assessment()
    reset_past_paper_quiz()
    reset_explain_test()
    st.session_state.quiz = {"current_question": None}
    st.session_state.pop("past_paper_current", None)
    st.session_state.pop("past_paper_revealed", None)

topics = get_topics(qualification)


def _jump_to_topic(unit, qtype, search_key):
    """Button callback: point the Unit / Topic selectors at a search result and clear the search box."""
    st.session_state.pop(f"qset_{qualification}_{unit}_{qtype}", None)
    st.session_state[f"unit_{qualification}"] = unit
    st.session_state[f"qtype_{qualification}_{unit}"] = qtype
    st.session_state[f"test_topics_{qualification}_{unit}"] = [qtype]
    st.session_state[search_key] = ""


if mode in ("Practice", "Test", "Past Paper Questions"):
    _search_key = f"topic_search_{qualification}"
    _query = st.text_input("Search for a topic", key=_search_key, placeholder="e.g. waves, ohm's law, kinetic energy…")
    _words = _query.lower().split()
    if _words:
        _matches = [(u, t) for u in topics for t in get_question_types(qualification, u)
                    if all(w in f"{u} {t}".lower() for w in _words)]
        if not _matches:
            st.caption("No topics match that search.")
        for _i, (_u, _t) in enumerate(_matches[:10]):
            st.button(f"{_t}  ·  {_u}", key=f"search_hit_{qualification}_{_i}", use_container_width=True,
                      on_click=_jump_to_topic, args=(_u, _t, _search_key))
        if len(_matches) > 10:
            st.caption(f"Showing 10 of {len(_matches)} matches — type more to narrow it down.")

topic  = st.selectbox("Unit", topics, key=f"unit_{qualification}")

if st.session_state.get("last_topic") != topic:
    st.session_state.last_topic = topic
    reset_explain_test()
    reset_test()
    reset_assessment()
    reset_past_paper_quiz()
    st.session_state.quiz = {"current_question": None}
    st.session_state.pop("past_paper_current", None)
    st.session_state.pop("past_paper_revealed", None)

user_id = user["id"] if user else None

# ── Practice Assessment (N4 only) ─────────────────────────────────────────────

if mode == "Practice Assessment":
    st.divider()
    render_assessment(topic, qualification, user_id=user_id)
    st.stop()

# ── Past Paper Quiz (unit-level, N5 & Higher) ─────────────────────────────────

if mode == "Past Paper Quiz":
    st.divider()
    render_past_paper_quiz(topic, qualification, user_id=user_id)
    st.stop()

# ── Explain Test (unit or whole course; Higher & Advanced Higher) ─────────────

if mode == EXPLAIN_TEST:
    st.divider()
    render_explain_test(topic, qualification, user_id=user_id)
    st.stop()

# ── Unit Assessment (unit-level exam-style questions, N5 & Higher) ────────────

if mode == UNIT_ASSESSMENT:
    st.divider()
    render_unit_assessment(topic, qualification, user_id=user_id)
    st.stop()

# ── Mixed Practice (unit-level, every level) ──────────────────────────────────

if mode == MIXED_PRACTICE:
    st.divider()
    render_mixed_practice(topic, qualification, user_id=user_id)
    st.stop()

# ── Question type selection ───────────────────────────────────────────────────

question_types = get_question_types(qualification, topic)

if not question_types:
    st.info("No questions available for this unit yet — check back soon!")
    st.stop()

if mode == "Test":
    selected_types = st.multiselect(
        "Topics (pick one or more)", question_types, default=question_types[:1], format_func=labelled(qualification, topic),
        key=f"test_topics_{qualification}_{topic}",
    )
    if not selected_types:
        st.info("Pick at least one topic to be tested on.")
        st.stop()
    if len(selected_types) > 1 and EXAM_STYLE in selected_types:
        st.warning("Exam-style questions are a test of their own — remove it to mix the other topics.")
        st.stop()
    question_type = selected_types[0] if len(selected_types) == 1 else " + ".join(selected_types)
else:
    selected_types = None
    question_type = st.selectbox("Topic", question_types, key=f"qtype_{qualification}_{topic}",
                                 format_func=labelled(qualification, topic))

if st.session_state.get("last_question_type") != question_type:
    st.session_state.last_question_type = question_type
    st.session_state.pop("last_sub_type", None)
    reset_test()
    st.session_state.quiz = {"current_question": None}
    st.session_state.pop("past_paper_current", None)
    st.session_state.pop("past_paper_revealed", None)

if mode == "Past Paper Questions":
    st.divider()
    render_past_papers(topic, question_type, qualification)
    st.stop()

# Some topics also offer their own exam-style questions and (in Practice) real explain questions.
topic_exams = get_topic_exams(qualification, topic, question_type) if not (selected_types and len(selected_types) > 1) else {}
explain_questions = get_explain_questions(qualification, topic, question_type) if mode == "Practice" else []
question_sets = ["Standard"] + (["Exam style"] if topic_exams else []) + (["Explain"] if explain_questions else [])
question_set = "Standard"
if len(question_sets) > 1:
    qset_key = f"qset_{qualification}_{topic}_{question_type}" + ("" if mode == "Practice" else "_test")
    question_set = st.radio("Questions", question_sets, horizontal=True, key=qset_key)
if st.session_state.get("last_question_set", "Standard") != question_set:
    reset_test()
    st.session_state.quiz = {"current_question": None}
st.session_state.last_question_set = question_set

if question_set == "Explain":
    st.divider()
    render_explain(explain_questions, f"{topic}_{question_type}", user_id=user_id,
                   qualification=qualification, unit=topic, topic=question_type)
    st.stop()

if question_set == "Exam style":
    if mode == "Practice":
        name = st.selectbox("Exam question", list(topic_exams), key=f"exam_{topic}_{question_type}")
        if st.session_state.get("last_topic_exam") != name:
            st.session_state.last_topic_exam = name
            st.session_state.quiz = {"current_question": None}
        st.divider()
        render_practice(topic, question_type, qualification,
                        lambda: topic_exams[name](level=qualification), user_id=user["id"])
    else:
        st.divider()
        render_test(topic, question_type, qualification,
                    make_topic_exam_generator(qualification, topic, question_type),
                    user_id=user["id"], num_questions=len(topic_exams))
    st.stop()

sub_types = get_sub_types(qualification, topic, question_type)
if sub_types and mode != "Test":
    sub_type = st.selectbox("Question Style", sub_types, key=f"style_{qualification}_{topic}_{question_type}")
    if st.session_state.get("last_sub_type") != sub_type:
        st.session_state.last_sub_type = sub_type
        reset_test()
        st.session_state.quiz = {"current_question": None}
else:
    # A Test mixes question styles within the topic rather than pinning one.
    sub_type = None
    st.session_state.pop("last_sub_type", None)

# ── Background videos (N5 only) ───────────────────────────────────────────────

multi_topic = bool(selected_types) and len(selected_types) > 1

if qualification in ("National 5", "Crash Higher") and not multi_topic:
    videos = get_background_videos(topic, question_type, qualification=qualification)
    with st.expander("📺 Background"):
        if videos:
            for v in videos:
                st.markdown(f"- [{v['title']}]({v['url']})")
        else:
            st.caption("No background videos added yet for this topic.")

if multi_topic:
    generate_fn = canonical_question = hand_example = None
else:
    generate_fn = lambda: generate_question(qualification, topic, question_type, sub_type=sub_type)
    canonical_question = get_canonical_question(generate_fn)

    notes = notes_for(canonical_question)
    if notes:
        with st.expander("📚 Notes"):
            st.markdown(format_math(notes))

    # A hand-authored example only exists where it matches every question the
    # generator produces; otherwise Practice derives one matching the generated question.
    hand_example = get_examples(topic, question_type, sub_type=sub_type)

st.divider()

# ── Route to practice or test ─────────────────────────────────────────────────

if mode == "Test":
    if multi_topic:
        test_generate_fn = make_multi_test_generator(qualification, topic, selected_types)
        render_test(topic, question_type, qualification, test_generate_fn, user_id=user_id,
                    num_questions=multi_test_length(len(selected_types)), mixed=True)
    else:
        test_generate_fn = make_test_generator(qualification, topic, question_type)
        render_test(topic, question_type, qualification, test_generate_fn, user_id=user_id,
                    example=hand_example or format_example(canonical_question),
                    num_questions=test_length(qualification, topic, question_type),
                    exam_style=is_exam_style_test(qualification, topic, question_type))
else:
    render_practice(topic, question_type, qualification, generate_fn, user_id=user_id, example=hand_example)
