"""Safe JSON file storage for CyberSafe user registration records.

IMPORTANT LIMITATION:
This module stores registered user records locally in `data/users.json` as
required for this educational college project. Streamlit Community Cloud uses
ephemeral local storage and does not guarantee persistence across restarts,
redeployments, or container replacements.
"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DEFAULT_USERS_FILE = DATA_DIR / "users.json"

REQUIRED_USER_KEYS = ("user_id", "full_name", "email", "password_hash", "created_at")


def _resolve_users_file(users_file: Optional[Path] = None) -> Path:
    return Path(users_file) if users_file is not None else DEFAULT_USERS_FILE


def ensure_storage_initialized(users_file: Optional[Path] = None) -> Path:
    """Ensure the data directory and JSON user store exist with a valid list."""
    target = _resolve_users_file(users_file)
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        _atomic_write_json(target, [])
    return target


def _atomic_write_json(target: Path, payload: List[Dict[str, Any]]) -> None:
    """Write JSON atomically via a temp file in the same directory."""
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=".users_",
        suffix=".tmp",
        dir=str(target.parent),
        text=True,
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            json.dump(payload, tmp_file, indent=2, ensure_ascii=False)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        try:
            os.chmod(tmp_name, 0o600)
        except OSError:
            # Windows or restricted filesystems may not support POSIX chmod.
            pass
        os.replace(tmp_name, target)
    except Exception:
        if os.path.exists(tmp_name):
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
        raise


def _is_valid_user_record(record: Any) -> bool:
    if not isinstance(record, dict):
        return False
    for key in REQUIRED_USER_KEYS:
        value = record.get(key)
        if not isinstance(value, str) or not value.strip():
            return False
    return True


def load_users(users_file: Optional[Path] = None) -> Tuple[List[Dict[str, Any]], Optional[str]]:
    """Load user records safely from JSON.

    Returns:
        (users, warning_message). Never raises on missing, empty, or corrupted
        JSON files; malformed records are skipped cleanly.
    """
    target = _resolve_users_file(users_file)
    if not target.exists():
        try:
            ensure_storage_initialized(target)
        except OSError:
            return [], "Local user storage could not be initialized. Please check folder permissions."
        return [], None

    try:
        raw_content = target.read_text(encoding="utf-8")
    except OSError:
        return [], "Unable to read the local user data file. Using an empty user list safely."

    if not raw_content.strip():
        return [], "The local user data file was empty and has been treated safely as having no accounts."

    try:
        parsed = json.loads(raw_content)
    except json.JSONDecodeError:
        return (
            [],
            "The local user data file appears corrupted. To protect safety, CyberSafe could not load existing accounts.",
        )

    if not isinstance(parsed, list):
        return (
            [],
            "The local user data file had an unexpected format (expected a list). No accounts were loaded.",
        )

    valid_users = [record for record in parsed if _is_valid_user_record(record)]
    warning = None
    if len(valid_users) != len(parsed):
        warning = "Some incomplete entries in the local user data file were safely ignored."
    return valid_users, warning


def save_users(users: List[Dict[str, Any]], users_file: Optional[Path] = None) -> Tuple[bool, Optional[str]]:
    """Persist validated user records atomically to JSON."""
    target = _resolve_users_file(users_file)
    sanitized: List[Dict[str, Any]] = []
    for record in users:
        if _is_valid_user_record(record):
            sanitized.append(
                {
                    "user_id": record["user_id"].strip(),
                    "full_name": record["full_name"].strip(),
                    "email": record["email"].strip().lower(),
                    "password_hash": record["password_hash"],
                    "created_at": record["created_at"].strip(),
                }
            )
    try:
        _atomic_write_json(target, sanitized)
        return True, None
    except OSError:
        return False, "Could not save account data to local JSON storage. Please check write permissions."


def find_user_by_email(
    email: str,
    users_file: Optional[Path] = None,
) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    """Find a user record by case-insensitive email lookup."""
    normalized = (email or "").strip().lower()
    if not normalized:
        return None, None
    users, warning = load_users(users_file)
    for user in users:
        if user.get("email", "").strip().lower() == normalized:
            return user, warning
    return None, warning


def sanitize_public_user(record: Dict[str, Any]) -> Dict[str, str]:
    """Return a safe user profile dictionary with password hashes stripped."""
    return {
        "user_id": str(record.get("user_id", "")),
        "full_name": str(record.get("full_name", "")),
        "email": str(record.get("email", "")).lower(),
        "created_at": str(record.get("created_at", "")),
    }
