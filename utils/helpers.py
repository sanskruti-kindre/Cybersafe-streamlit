"""Pure helper functions for CyberSafe: password checking, quiz scoring, phishing lab, progress, and safe rendering."""

from __future__ import annotations

import html
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from utils.auth import validate_email

BASE_DIR = Path(__file__).resolve().parent.parent
IMAGES_DIR = BASE_DIR / "assets" / "images"

COMMON_WEAK_SUBSTRINGS = (
    "password",
    "passw0rd",
    "qwerty",
    "asdfgh",
    "zxcvbn",
    "123456",
    "12345",
    "654321",
    "admin",
    "welcome",
    "letmein",
    "monkey",
    "dragon",
    "iloveyou",
    "cybersafe",
    "abcd1234",
    "football",
    "baseball",
    "default",
    "login",
)

SEQUENTIAL_PATTERNS = (
    "abcdefghijklmnopqrstuvwxyz",
    "0123456789",
    "qwertyuiop",
    "asdfghjkl",
    "zxcvbnm",
)


def safe_escape(value: Any) -> str:
    """Safely HTML-escape any dynamic text inserted into styled HTML markup."""
    return html.escape(str(value if value is not None else ""), quote=True)


def get_image_path(filename: str) -> Optional[Path]:
    """Return a validated local asset path if the image exists under assets/images/."""
    clean_name = Path(filename).name
    if not clean_name or clean_name != filename:
        return None
    candidate = (IMAGES_DIR / clean_name).resolve()
    try:
        candidate.relative_to(IMAGES_DIR.resolve())
    except ValueError:
        return None
    return candidate if candidate.is_file() else None


def build_svg_fallback(title: str, subtitle: str = "CyberSafe Visual") -> str:
    """Return a lightweight inline SVG fallback card so layouts never break if an image is missing."""
    esc_title = safe_escape(title)
    esc_subtitle = safe_escape(subtitle)
    return f"""
    <div style="
        border-radius: 14px;
        border: 1px solid rgba(56, 189, 248, 0.24);
        background: linear-gradient(135deg, rgba(10, 20, 40, 0.96), rgba(15, 36, 70, 0.88));
        padding: 36px 28px;
        text-align: center;
        margin: 8px 0 18px 0;
    ">
      <svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#22D3EE" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" style="margin-bottom: 12px;">
        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
        <path d="M9 12l2 2 4-4"></path>
      </svg>
      <div style="color: #F8FAFC; font-size: 1.15rem; font-weight: 600; margin-bottom: 4px;">{esc_title}</div>
      <div style="color: #94A3B8; font-size: 0.9rem;">{esc_subtitle}</div>
    </div>
    """


def _has_sequence(lower_pw: str, seq_len: int = 4) -> bool:
    for seq in SEQUENTIAL_PATTERNS:
        rev_seq = seq[::-1]
        for idx in range(0, len(seq) - seq_len + 1):
            chunk = seq[idx : idx + seq_len]
            if chunk in lower_pw:
                return True
        for idx in range(0, len(rev_seq) - seq_len + 1):
            chunk = rev_seq[idx : idx + seq_len]
            if chunk in lower_pw:
                return True
    return False


def evaluate_password_strength(password: str) -> Dict[str, Any]:
    """Evaluate a sample password entirely in memory.

    Never writes, logs, or transmits the input password.
    No password checker can guarantee that a password is completely secure.
    """
    if not password:
        return {
            "score": 0,
            "label": "Empty",
            "color": "#64748B",
            "checks": {
                "length_8": False,
                "length_12": False,
                "lowercase": False,
                "uppercase": False,
                "digit": False,
                "symbol": False,
                "no_common_pattern": True,
                "no_repeats_or_seq": True,
            },
            "suggestions": ["Enter a sample password or passphrase to inspect its characteristics locally."],
            "disclaimer": "No automated tool can guarantee a password is completely secure. Always combine unique passwords with Two-Factor Authentication.",
        }

    length = len(password)
    lower_pw = password.lower()

    has_lower = bool(re.search(r"[a-z]", password))
    has_upper = bool(re.search(r"[A-Z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_symbol = bool(re.search(r"[^A-Za-z0-9\s]", password))
    has_space = bool(re.search(r"\s", password))
    length_8 = length >= 8
    length_12 = length >= 12
    length_16 = length >= 16

    matched_common = any(pattern in lower_pw for pattern in COMMON_WEAK_SUBSTRINGS)
    has_triple_repeat = bool(re.search(r"(.)\1\1", password))
    has_sequence = _has_sequence(lower_pw, 4)

    # Calculate transparent heuristic score out of 100
    score = 0
    if length >= 4:
        score += 8
    if length_8:
        score += 17
    if length_12:
        score += 15
    if length_16:
        score += 10
    if has_lower:
        score += 10
    if has_upper:
        score += 12
    if has_digit:
        score += 12
    if has_symbol:
        score += 16
    if has_space and length >= 14:
        score += 6

    if matched_common:
        score -= 32
    if has_triple_repeat:
        score -= 12
    if has_sequence:
        score -= 14

    if length < 6:
        score = min(score, 20)
    elif length < 8:
        score = min(score, 38)

    score = max(0, min(100, score))

    if score < 25:
        label, color = "Very Weak", "#EF4444"
    elif score < 45:
        label, color = "Weak", "#F97316"
    elif score < 68:
        label, color = "Fair", "#EAB308"
    elif score < 85:
        label, color = "Strong", "#22D3EE"
    else:
        label, color = "Very Strong", "#10B981"

    suggestions: List[str] = []
    if not length_8:
        suggestions.append("Increase the length to at least 12 characters (8 is the bare minimum).")
    elif not length_12:
        suggestions.append("Aim for 12–16+ characters, or use a random 4-word passphrase.")
    if not has_upper:
        suggestions.append("Add uppercase letters (A–Z) in unpredictable positions.")
    if not has_lower:
        suggestions.append("Include lowercase letters (a–z).")
    if not has_digit:
        suggestions.append("Mix in numbers (0–9) that are not birthdays or years.")
    if not has_symbol:
        suggestions.append("Add special symbols (such as !, @, #, %, &) to raise complexity.")
    if matched_common:
        suggestions.append("Remove common dictionary words or widely guessed patterns (e.g., 'password', 'qwerty', '123456').")
    if has_triple_repeat:
        suggestions.append("Avoid repeating the same character three or more times in a row.")
    if has_sequence:
        suggestions.append("Avoid sequential keyboard or number runs (e.g., 'abcd', '1234', 'qwer').")
    if not suggestions:
        suggestions.append("Good structure detected. Still ensure you never reuse this password across different sites and enable 2FA.")

    return {
        "score": score,
        "label": label,
        "color": color,
        "length": length,
        "checks": {
            "length_8": length_8,
            "length_12": length_12,
            "lowercase": has_lower,
            "uppercase": has_upper,
            "digit": has_digit,
            "symbol": has_symbol,
            "no_common_pattern": not matched_common,
            "no_repeats_or_seq": not (has_triple_repeat or has_sequence),
        },
        "suggestions": suggestions,
        "disclaimer": (
            "Heuristic estimate only — no checker can guarantee a password is completely secure. "
            "Never enter a real banking, email, or primary password into any online testing form."
        ),
    }


def calculate_learning_progress(
    completed_ids: Sequence[str],
    modules: Sequence[Dict[str, Any]],
) -> Dict[str, Any]:
    """Calculate learning module completion counts, percentage, and next recommended module."""
    valid_ids = [m["id"] for m in modules]
    completed_set: Set[str] = {mid for mid in completed_ids if mid in valid_ids}
    total = len(valid_ids)
    done = len(completed_set)
    pct = round((done / total) * 100) if total > 0 else 0
    next_module = next((m for m in modules if m["id"] not in completed_set), None)
    return {
        "completed_count": done,
        "total_count": total,
        "percentage": pct,
        "completed_set": completed_set,
        "next_module": next_module,
    }


def evaluate_phishing_scenario(
    scenario: Dict[str, Any],
    user_verdict: str,
    selected_flags: Sequence[str],
) -> Dict[str, Any]:
    """Grade an educational phishing lab submission and return constructive feedback."""
    expected_verdict = scenario["correct_verdict"]
    verdict_correct = user_verdict == expected_verdict
    expected_flags = set(scenario.get("red_flags", []))
    chosen_flags = set(selected_flags)

    caught_flags = sorted(expected_flags & chosen_flags)
    missed_flags = sorted(expected_flags - chosen_flags)
    extra_flags = sorted(chosen_flags - expected_flags)

    if scenario["is_phishing"]:
        flag_ratio = (len(caught_flags) / len(expected_flags)) if expected_flags else 1.0
        accuracy = round((0.5 if verdict_correct else 0.0) * 100 + flag_ratio * 50)
    else:
        penalty = min(len(extra_flags) * 20, 40)
        accuracy = (100 - penalty) if verdict_correct else max(0, 40 - penalty)

    return {
        "scenario_id": scenario["id"],
        "verdict_correct": verdict_correct,
        "expected_verdict": expected_verdict,
        "caught_flags": caught_flags,
        "missed_flags": missed_flags,
        "extra_flags": extra_flags,
        "accuracy": accuracy,
        "explanation": scenario["explanation"],
        "safe_action": scenario["safe_action"],
    }


def score_quiz(
    questions: Sequence[Dict[str, Any]],
    answers: Dict[Any, int],
) -> Dict[str, Any]:
    """Score the cybersecurity awareness quiz and compute topic-wise feedback."""
    total = len(questions)
    correct = 0
    incorrect = 0
    unanswered = 0
    topic_stats: Dict[str, Dict[str, int]] = {}
    review: List[Dict[str, Any]] = []

    for idx, q in enumerate(questions):
        topic = q["topic"]
        topic_stats.setdefault(topic, {"correct": 0, "total": 0})
        topic_stats[topic]["total"] += 1

        chosen = answers.get(idx)
        if chosen is None:
            chosen = answers.get(str(idx))
        right_idx = int(q["answer_index"])

        if chosen is None:
            unanswered += 1
            is_correct = False
            status = "Unanswered"
        elif int(chosen) == right_idx:
            correct += 1
            topic_stats[topic]["correct"] += 1
            is_correct = True
            status = "Correct"
        else:
            incorrect += 1
            is_correct = False
            status = "Incorrect"

        review.append(
            {
                "index": idx,
                "question": q["question"],
                "topic": topic,
                "status": status,
                "is_correct": is_correct,
                "chosen_index": chosen,
                "chosen_text": q["options"][int(chosen)] if chosen is not None and 0 <= int(chosen) < len(q["options"]) else "Not answered",
                "correct_index": right_idx,
                "correct_text": q["options"][right_idx],
                "explanation": q["explanation"],
            }
        )

    pct = round((correct / total) * 100) if total > 0 else 0
    if pct >= 85:
        performance = "Excellent cyber awareness! Keep practicing cautious verification habits."
    elif pct >= 65:
        performance = "Solid foundation. Review the topics below where you missed a question."
    elif pct >= 45:
        performance = "Developing awareness. Spend a few minutes in the Learning Zone and Scam Awareness sections."
    else:
        performance = "Good starting point. Revisit the core guides and try the quiz again to boost confidence."

    topic_breakdown: List[Dict[str, Any]] = []
    for topic, data in topic_stats.items():
        t_pct = round((data["correct"] / data["total"]) * 100) if data["total"] else 0
        topic_breakdown.append(
            {
                "topic": topic,
                "correct": data["correct"],
                "total": data["total"],
                "percentage": t_pct,
            }
        )

    topic_breakdown.sort(key=lambda item: (item["percentage"], item["topic"]))

    return {
        "total_questions": total,
        "correct": correct,
        "incorrect": incorrect,
        "unanswered": unanswered,
        "score_percent": pct,
        "performance_message": performance,
        "topic_breakdown": topic_breakdown,
        "review": review,
    }


def validate_feedback_input(name: str, email: str, message: str) -> Optional[str]:
    """Validate contact/feedback form input cleanly."""
    clean_name = (name or "").strip()
    clean_msg = (message or "").strip()
    if len(clean_name) < 2:
        return "Please enter your name (at least 2 characters)."
    email_ok, email_err = validate_email(email)
    if not email_ok:
        return email_err
    if len(clean_msg) < 10:
        return "Please include a feedback message of at least 10 characters."
    if len(clean_msg) > 2000:
        return "Feedback message must be 2,000 characters or fewer."
    return None
