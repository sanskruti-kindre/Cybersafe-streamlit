"""Authentication and per-user session state management for CyberSafe.

Security notes:
- Passwords are hashed using bcrypt with an adaptive work factor (12 rounds).
- Plain-text passwords are never written to disk, logged, or placed in session state.
- Password hashes are never returned to UI components or stored in session state.
- There are intentionally no Admin accounts, Admin logins, or hardcoded credentials.
"""

from __future__ import annotations

import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, MutableMapping, Optional, Tuple

try:
    import bcrypt  # type: ignore
except ImportError:  # pragma: no cover - surfaced clearly at runtime if missing
    bcrypt = None

from utils.storage import find_user_by_email, load_users, sanitize_public_user, save_users

EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$")
MAX_BCRYPT_BYTES = 72
MIN_PASSWORD_LENGTH = 8
BCRYPT_ROUNDS = 12


def _require_bcrypt() -> Any:
    if bcrypt is None:
        raise RuntimeError(
            "The 'bcrypt' package is required for password hashing. Install dependencies with: pip install -r requirements.txt"
        )
    return bcrypt


def hash_password(plain_password: str) -> str:
    """Hash a plain-text password using bcrypt."""
    lib = _require_bcrypt()
    encoded = plain_password.encode("utf-8")
    if len(encoded) > MAX_BCRYPT_BYTES:
        raise ValueError("Password must be 72 bytes or fewer for bcrypt hashing.")
    salt = lib.gensalt(rounds=BCRYPT_ROUNDS)
    return lib.hashpw(encoded, salt).decode("utf-8")


def verify_password(plain_password: str, stored_hash: str) -> bool:
    """Verify a plain-text password against a stored bcrypt hash."""
    if not plain_password or not stored_hash:
        return False
    encoded = plain_password.encode("utf-8")
    if len(encoded) > MAX_BCRYPT_BYTES:
        return False
    lib = _require_bcrypt()
    try:
        return bool(lib.checkpw(encoded, stored_hash.encode("utf-8")))
    except (ValueError, TypeError):
        return False


def validate_email(email: str) -> Tuple[bool, Optional[str]]:
    """Validate basic email formatting safely."""
    cleaned = (email or "").strip()
    if not cleaned:
        return False, "Email address is required."
    if len(cleaned) > 254:
        return False, "Email address is too long."
    if ".." in cleaned or not EMAIL_PATTERN.match(cleaned):
        return False, "Please enter a valid email address (for example, name@example.com)."
    return True, None


def validate_full_name(full_name: str) -> Tuple[bool, Optional[str]]:
    """Validate the user's full name field."""
    cleaned = (full_name or "").strip()
    if not cleaned:
        return False, "Full name is required."
    if len(cleaned) < 2:
        return False, "Full name must be at least 2 characters long."
    if len(cleaned) > 80:
        return False, "Full name must be 80 characters or fewer."
    return True, None


def validate_registration_input(
    full_name: str,
    email: str,
    password: str,
    confirm_password: str,
) -> Optional[str]:
    """Return a clear error message if registration input is invalid, else None."""
    name_ok, name_err = validate_full_name(full_name)
    if not name_ok:
        return name_err

    email_ok, email_err = validate_email(email)
    if not email_ok:
        return email_err

    if not password:
        return "Password is required."
    if len(password) < MIN_PASSWORD_LENGTH:
        return f"Password must be at least {MIN_PASSWORD_LENGTH} characters long."
    if len(password.encode("utf-8")) > MAX_BCRYPT_BYTES:
        return f"Password must not exceed {MAX_BCRYPT_BYTES} bytes."
    if not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
        return "Password must include at least one letter and one number."
    if not confirm_password:
        return "Please confirm your password."
    if password != confirm_password:
        return "Password and confirm password do not match."
    return None


def register_user(
    full_name: str,
    email: str,
    password: str,
    confirm_password: str,
    users_file: Optional[Path] = None,
    hash_fn: Optional[Callable[[str], str]] = None,
) -> Tuple[bool, str, Optional[Dict[str, str]]]:
    """Register a new user in local JSON storage with bcrypt password hashing."""
    validation_error = validate_registration_input(full_name, email, password, confirm_password)
    if validation_error:
        return False, validation_error, None

    normalized_name = full_name.strip()
    normalized_email = email.strip().lower()

    users, load_warning = load_users(users_file)
    if load_warning and "corrupted" in load_warning.lower():
        return (
            False,
            "Registration is paused because the local user data file is corrupted. Fix or reset data/users.json before adding accounts.",
            None,
        )

    for existing in users:
        if existing.get("email", "").strip().lower() == normalized_email:
            return False, "An account with this email address is already registered.", None

    hasher = hash_fn or hash_password
    try:
        pw_hash = hasher(password)
    except (RuntimeError, ValueError) as exc:
        return False, str(exc), None

    new_record = {
        "user_id": f"USR-{uuid.uuid4().hex[:12].upper()}",
        "full_name": normalized_name,
        "email": normalized_email,
        "password_hash": pw_hash,
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }
    users.append(new_record)

    saved, save_error = save_users(users, users_file)
    if not saved:
        return False, save_error or "Could not save your account.", None

    return True, "Account created successfully. You can now log in.", sanitize_public_user(new_record)


def authenticate_user(
    email: str,
    password: str,
    users_file: Optional[Path] = None,
    verify_fn: Optional[Callable[[str, str], bool]] = None,
) -> Tuple[bool, str, Optional[Dict[str, str]]]:
    """Verify user credentials against the stored bcrypt hash."""
    email_ok, email_err = validate_email(email)
    if not email_ok:
        return False, email_err or "Invalid email address.", None
    if not password:
        return False, "Password is required.", None

    user, load_warning = find_user_by_email(email, users_file)
    if load_warning and "corrupted" in load_warning.lower():
        return (
            False,
            "Login is unavailable because the local user data file is corrupted.",
            None,
        )

    if user is None:
        return False, "Invalid email or password.", None

    verifier = verify_fn or verify_password
    try:
        valid = verifier(password, user.get("password_hash", ""))
    except RuntimeError as exc:
        return False, str(exc), None

    if not valid:
        return False, "Invalid email or password.", None

    return True, "Welcome back! You are now signed in.", sanitize_public_user(user)


def _new_empty_workspace() -> Dict[str, Any]:
    return {
        "completed_modules": [],
        "quiz_attempts": [],
        "safety_checklist": {},
        "phishing_results": {},
        "quiz_state": {
            "index": 0,
            "answers": {},
            "submitted": False,
            "latest_result": None,
        },
    }


def init_session_state(session: MutableMapping[str, Any]) -> None:
    """Initialize required Streamlit session state keys safely."""
    session.setdefault("active_page", "Home")
    session.setdefault("current_user", None)
    session.setdefault("user_workspaces", {})
    session.setdefault("guest_workspace", _new_empty_workspace())
    session.setdefault("feedback_submissions_count", 0)
    session.setdefault("last_auth_notice", None)


def login_session(session: MutableMapping[str, Any], safe_user: Dict[str, str]) -> None:
    """Attach a sanitized user profile to session state and ensure isolated workspace."""
    init_session_state(session)
    # Double-check password_hash can never enter session state.
    clean_user = sanitize_public_user(safe_user)
    session["current_user"] = clean_user
    workspaces = session["user_workspaces"]
    uid = clean_user["user_id"]
    if uid not in workspaces:
        workspaces[uid] = _new_empty_workspace()


def logout_session(session: MutableMapping[str, Any]) -> None:
    """Clear active authenticated user while keeping other stored session workspaces isolated."""
    init_session_state(session)
    session["current_user"] = None
    session["active_page"] = "Home"


def get_current_user(session: MutableMapping[str, Any]) -> Optional[Dict[str, str]]:
    """Return the currently authenticated user's sanitized profile, or None."""
    init_session_state(session)
    user = session.get("current_user")
    if isinstance(user, dict) and user.get("user_id"):
        return sanitize_public_user(user)
    return None


def get_active_workspace(session: MutableMapping[str, Any]) -> Dict[str, Any]:
    """Return the isolated workspace for the logged-in user, or guest workspace if signed out."""
    init_session_state(session)
    user = get_current_user(session)
    if user:
        uid = user["user_id"]
        workspaces = session["user_workspaces"]
        if uid not in workspaces:
            workspaces[uid] = _new_empty_workspace()
        return workspaces[uid]
    return session["guest_workspace"]
