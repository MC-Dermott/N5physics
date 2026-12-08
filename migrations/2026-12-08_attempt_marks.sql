-- Marks for self-marked explain questions. Run once in the Supabase SQL Editor.
-- Until it is run the app still records each attempt, as right (full marks) or not.
ALTER TABLE question_attempts      ADD COLUMN IF NOT EXISTS marks_awarded   INTEGER;
ALTER TABLE question_attempts      ADD COLUMN IF NOT EXISTS marks_available INTEGER;
ALTER TABLE test_question_attempts ADD COLUMN IF NOT EXISTS marks_awarded   INTEGER;
ALTER TABLE test_question_attempts ADD COLUMN IF NOT EXISTS marks_available INTEGER;
