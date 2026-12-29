"""Unit tests for CyberSafe pure Python modules (storage, auth, password checker, quiz, phishing lab, progress)."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from utils.auth import (
    authenticate_user,
    get_active_workspace,
    get_current_user,
    init_session_state,
    login_session,
    logout_session,
    register_user,
    validate_email,
    validate_registration_input,
)
from utils.content import LEARNING_MODULES, PHISHING_SCENARIOS, QUIZ_QUESTIONS
from utils.helpers import (
    build_svg_fallback,
    calculate_learning_progress,
    evaluate_password_strength,
    evaluate_phishing_scenario,
    get_image_path,
    score_quiz,
    validate_feedback_input,
)
from utils.storage import ensure_storage_initialized, load_users, sanitize_public_user, save_users

try:
    import bcrypt as _real_bcrypt  # noqa: F401

    HAS_REAL_BCRYPT = True
except ImportError:
    HAS_REAL_BCRYPT = False


def _stub_hash(plain: str) -> str:
    """Deterministic stub hasher used ONLY when bcrypt is absent in the test environment."""
    return "stub$" + hashlib.sha256(plain.encode("utf-8")).hexdigest()


def _stub_verify(plain: str, stored_hash: str) -> bool:
    return stored_hash == _stub_hash(plain)


class TestStorage(unittest.TestCase):
    def test_missing_file_initializes_clean_empty_list(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "data" / "users.json"
            users, warning = load_users(target)
            self.assertEqual(users, [])
            self.assertIsNone(warning)
            self.assertTrue(target.exists())
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")), [])

    def test_corrupted_json_handled_safely(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "users.json"
            target.write_text("{not valid json!!!", encoding="utf-8")
            users, warning = load_users(target)
            self.assertEqual(users, [])
            self.assertIsNotNone(warning)
            self.assertIn("corrupted", warning.lower())

    def test_non_list_json_handled_safely(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "users.json"
            target.write_text('{"unexpected": true}', encoding="utf-8")
            users, warning = load_users(target)
            self.assertEqual(users, [])
            self.assertIsNotNone(warning)

    def test_empty_file_handled_safely(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "users.json"
            target.write_text("   \n ", encoding="utf-8")
            users, warning = load_users(target)
            self.assertEqual(users, [])
            self.assertIsNotNone(warning)

    def test_save_and_sanitize_strip_hash(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = ensure_storage_initialized(Path(tmp) / "users.json")
            ok, err = save_users(
                [
                    {
                        "user_id": "USR-TEST1",
                        "full_name": "Asha Rao",
                        "email": "ASHA@Example.COM",
                        "password_hash": "$2b$12$examplehashvalue",
                        "created_at": "2026-01-01 10:00 UTC",
                    }
                ],
                target,
            )
            self.assertTrue(ok)
            self.assertIsNone(err)
            loaded, warn = load_users(target)
            self.assertIsNone(warn)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0]["email"], "asha@example.com")
            public = sanitize_public_user(loaded[0])
            self.assertNotIn("password_hash", public)


class TestAuthAndSessions(unittest.TestCase):
    def test_email_validation(self) -> None:
        self.assertTrue(validate_email("student@college.edu")[0])
        self.assertFalse(validate_email("not-an-email")[0])
        self.assertFalse(validate_email("a..b@example.com")[0])
        self.assertFalse(validate_email("")[0])

    def test_registration_validation(self) -> None:
        self.assertIsNotNone(validate_registration_input("A", "a@b.com", "SafePass1", "SafePass1"))
        self.assertIsNotNone(validate_registration_input("Ananya", "bad", "SafePass1", "SafePass1"))
        self.assertIsNotNone(validate_registration_input("Ananya", "a@b.com", "short1", "short1"))
        self.assertIsNotNone(validate_registration_input("Ananya", "a@b.com", "NoDigitsHere", "NoDigitsHere"))
        self.assertIsNotNone(validate_registration_input("Ananya", "a@b.com", "SafePass1", "Different2"))
        self.assertIsNone(validate_registration_input("Ananya Patel", "a@b.com", "SafePass1", "SafePass1"))

    def test_register_duplicate_login_and_isolation(self) -> None:
        hash_fn = None if HAS_REAL_BCRYPT else _stub_hash
        verify_fn = None if HAS_REAL_BCRYPT else _stub_verify

        with tempfile.TemporaryDirectory() as tmp:
            users_file = Path(tmp) / "users.json"

            ok1, msg1, user1 = register_user(
                "Rohan Mehta",
                "rohan@example.com",
                "CyberLearn9!",
                "CyberLearn9!",
                users_file=users_file,
                hash_fn=hash_fn,
            )
            self.assertTrue(ok1, msg1)
            self.assertIsNotNone(user1)
            self.assertNotIn("password_hash", user1)

            # Plain-text password must never exist on disk
            raw = users_file.read_text(encoding="utf-8")
            self.assertNotIn("CyberLearn9!", raw)

            # Duplicate email check (case-insensitive)
            ok_dup, msg_dup, _ = register_user(
                "Rohan Duplicate",
                "ROHAN@example.com",
                "AnotherPass9!",
                "AnotherPass9!",
                users_file=users_file,
                hash_fn=hash_fn,
            )
            self.assertFalse(ok_dup)
            self.assertIn("already registered", msg_dup.lower())

            # Wrong password rejected
            ok_bad, _, _ = authenticate_user(
                "rohan@example.com",
                "WrongPass9!",
                users_file=users_file,
                verify_fn=verify_fn,
            )
            self.assertFalse(ok_bad)

            # Correct login succeeds
            ok_good, _, logged_user = authenticate_user(
                "rohan@example.com",
                "CyberLearn9!",
                users_file=users_file,
                verify_fn=verify_fn,
            )
            self.assertTrue(ok_good)
            self.assertIsNotNone(logged_user)
            self.assertNotIn("password_hash", logged_user)

            # Register second user and verify session workspace isolation
            ok2, _, user2 = register_user(
                "Meera Nair",
                "meera@example.com",
                "SafeGuard8#",
                "SafeGuard8#",
                users_file=users_file,
                hash_fn=hash_fn,
            )
            self.assertTrue(ok2)

            session = {}
            init_session_state(session)
            login_session(session, user1)
            ws1 = get_active_workspace(session)
            ws1["completed_modules"].append("mod_intro")
            logout_session(session)
            self.assertIsNone(get_current_user(session))

            login_session(session, user2)
            ws2 = get_active_workspace(session)
            self.assertEqual(ws2["completed_modules"], [])


class TestHelpersAndContent(unittest.TestCase):
    def test_password_strength_checker(self) -> None:
        empty = evaluate_password_strength("")
        self.assertEqual(empty["score"], 0)
        self.assertEqual(empty["label"], "Empty")

        weak = evaluate_password_strength("password123")
        self.assertLess(weak["score"], 50)
        self.assertFalse(weak["checks"]["no_common_pattern"])

        strong = evaluate_password_strength("Tr9!kM2$pQ7#vX4&")
        self.assertGreaterEqual(strong["score"], 85)
        self.assertIn(strong["label"], ("Strong", "Very Strong"))

    def test_quiz_has_minimum_15_questions_and_scores_correctly(self) -> None:
        self.assertGreaterEqual(len(QUIZ_QUESTIONS), 15)
        # All correct
        perfect_answers = {i: q["answer_index"] for i, q in enumerate(QUIZ_QUESTIONS)}
        perfect_result = score_quiz(QUIZ_QUESTIONS, perfect_answers)
        self.assertEqual(perfect_result["score_percent"], 100)
        self.assertEqual(perfect_result["correct"], len(QUIZ_QUESTIONS))
        self.assertEqual(perfect_result["incorrect"], 0)
        self.assertEqual(perfect_result["unanswered"], 0)

        # Partial with unanswered
        partial = {0: QUIZ_QUESTIONS[0]["answer_index"], 1: (QUIZ_QUESTIONS[1]["answer_index"] + 1) % 4}
        part_result = score_quiz(QUIZ_QUESTIONS, partial)
        self.assertEqual(part_result["correct"], 1)
        self.assertEqual(part_result["incorrect"], 1)
        self.assertEqual(part_result["unanswered"], len(QUIZ_QUESTIONS) - 2)
        self.assertGreater(len(part_result["topic_breakdown"]), 0)

    def test_learning_progress_tracking(self) -> None:
        empty_prog = calculate_learning_progress([], LEARNING_MODULES)
        self.assertEqual(empty_prog["percentage"], 0)
        self.assertEqual(empty_prog["completed_count"], 0)
        self.assertIsNotNone(empty_prog["next_module"])

        full_prog = calculate_learning_progress([m["id"] for m in LEARNING_MODULES], LEARNING_MODULES)
        self.assertEqual(full_prog["percentage"], 100)
        self.assertIsNone(full_prog["next_module"])

    def test_phishing_lab_evaluation(self) -> None:
        phish_scn = next(s for s in PHISHING_SCENARIOS if s["is_phishing"])
        res = evaluate_phishing_scenario(phish_scn, "Suspicious / Phishing", phish_scn["red_flags"])
        self.assertTrue(res["verdict_correct"])
        self.assertEqual(res["accuracy"], 100)
        self.assertEqual(res["missed_flags"], [])

        legit_scn = next(s for s in PHISHING_SCENARIOS if not s["is_phishing"])
        res_legit = evaluate_phishing_scenario(legit_scn, "Likely Legitimate", [])
        self.assertTrue(res_legit["verdict_correct"])
        self.assertEqual(res_legit["accuracy"], 100)

    def test_feedback_validation(self) -> None:
        self.assertIsNotNone(validate_feedback_input("A", "a@b.com", "Great portal!"))
        self.assertIsNotNone(validate_feedback_input("Ananya", "bad-email", "Great portal!"))
        self.assertIsNotNone(validate_feedback_input("Ananya", "a@b.com", "Too short"))
        self.assertIsNone(validate_feedback_input("Ananya", "a@b.com", "Really helpful explanations on UPI safety."))

    def test_image_lookup_and_svg_fallback(self) -> None:
        # Traversal attempts must be rejected
        self.assertIsNone(get_image_path("../app.py"))
        # Missing asset returns None and fallback escapes HTML
        self.assertIsNone(get_image_path("does_not_exist.jpg"))
        svg = build_svg_fallback("<script>alert(1)</script>", "Safe subtitle")
        self.assertNotIn("<script>", svg)
        self.assertIn("&lt;script&gt;", svg)


if __name__ == "__main__":
    unittest.main()
