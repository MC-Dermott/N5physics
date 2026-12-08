from core.db.client import get_supabase


def _insert_attempt(table: str, row: dict, marks, out_of):
    """marks / out_of are sent for self-marked questions. If the database hasn't had the marks migration
    (2026-12-08) the attempt is still saved without them."""
    extra = {"marks_awarded": marks, "marks_available": out_of} if out_of else {}
    for data in ([{**row, **extra}, row] if extra else [row]):
        try:
            get_supabase().table(table).insert(data).execute()
            return
        except Exception:
            pass  # Don't break the app if tracking fails


def save_practice_attempt(user_id: str, qualification: str, topic: str, question_type: str, correct: bool,
                          marks: int | None = None, out_of: int | None = None):
    _insert_attempt("question_attempts", {
        "user_id": user_id,
        "qualification": qualification,
        "topic": topic,
        "question_type": question_type,
        "correct": correct,
    }, marks, out_of)


def save_test_result(user_id: str, qualification: str, topic: str, question_type: str, score: int, total: int,
                     assignment_id: str | None = None, review_state: dict | None = None) -> bool:
    """Returns True if saved. assignment_id is only sent when set, so ordinary tests still save
    on a database that hasn't had the assignments migration run yet. For an assignment test, review_state (the
    finished test's session dict) is stored so the pupil can look back over it (core/db/reviews.py)."""
    row = {
        "user_id": user_id,
        "qualification": qualification,
        "topic": topic,
        "question_type": question_type,
        "score": score,
        "total": total,
    }
    if assignment_id:
        row["assignment_id"] = assignment_id
    try:
        saved = getattr(get_supabase().table("test_results").insert(row).execute(), "data", None)
        if review_state and saved and assignment_id:
            from core.db.reviews import save_review
            save_review(saved[0]["id"], review_state)
        return True
    except Exception:
        return False  # Don't break the app if tracking fails


def save_test_feedback(user_id: str, qualification: str, feedback: list):
    """Every question of a finished test, with the mistake made or the marks a pupil gave themselves."""
    from utils.scoring import item_marks
    from utils.written import is_written

    for result_type, distractor, q in feedback:
        mistake = distractor.get("mistake") if result_type == "distractor" and distractor else None
        marks, out_of = item_marks(result_type, distractor, q) if is_written(q) else (None, None)
        save_test_question_attempt(user_id, qualification, q.topic, q.question_type,
                                   result_type == "correct", mistake, marks=marks, out_of=out_of)


def save_test_question_attempt(user_id: str, qualification: str, topic: str,
                                question_type: str, correct: bool, mistake: str | None = None,
                                marks: int | None = None, out_of: int | None = None):
    _insert_attempt("test_question_attempts", {
        "user_id": user_id,
        "qualification": qualification,
        "topic": topic,
        "question_type": question_type,
        "correct": correct,
        "mistake": mistake,
    }, marks, out_of)
