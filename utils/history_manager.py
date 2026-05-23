"""
utils/history_manager.py
─────────────────────────────────────────────────────────────────────────────
Per-user conversation / session history for LENS.

Storage layout (relative to project root):
  users/
    <username>/
      sessions/
        <session_id>.json   ← full session payload

Each session JSON contains:
  {
    "id":          "<uuid>",
    "title":       "...",
    "source":      "...",
    "created_at":  "<ISO timestamp>",
    "summary":     "...",
    "transcript":  "...",
    "action_items":  "...",
    "key_decisions": "...",
    "open_questions": "...",
    "chat_history": [...]
  }
"""

import os
import json
import uuid
from datetime import datetime, timezone
from typing import Optional

# ── Paths ─────────────────────────────────────────────────────────────────────
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_USERS_DIR = os.path.join(_ROOT, "users")


def _sessions_dir(username: str) -> str:
    path = os.path.join(_USERS_DIR, username, "sessions")
    os.makedirs(path, exist_ok=True)
    return path


def _session_path(username: str, session_id: str) -> str:
    return os.path.join(_sessions_dir(username), f"{session_id}.json")


# ── Public API ────────────────────────────────────────────────────────────────

def save_session(username: str, result: dict, chat_history: list | None = None) -> str:
    """
    Persist a completed analysis as a named session for *username*.

    Parameters
    ----------
    username     : logged-in user
    result       : the st.session_state.result dict (title, summary, etc.)
    chat_history : optional list of {"role":..., "content":...} dicts

    Returns
    -------
    session_id : str  — the UUID of the newly saved session
    """
    session_id = str(uuid.uuid4())
    payload = {
        "id":             session_id,
        "title":          result.get("title", "Untitled Session"),
        "source":         result.get("source", ""),
        "created_at":     datetime.now(timezone.utc).isoformat(),
        "summary":        result.get("summary", ""),
        "transcript":     result.get("transcript", ""),
        "action_items":   result.get("action_items", ""),
        "key_decisions":  result.get("key_decisions", ""),
        "open_questions": result.get("open_questions", ""),
        "chat_history":   chat_history or [],
    }
    path = _session_path(username, session_id)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    return session_id


def list_sessions(username: str) -> list[dict]:
    """
    Return a list of session metadata dicts for *username*, sorted newest-first.
    Each dict: {id, title, source, created_at}
    """
    sdir = _sessions_dir(username)
    sessions = []
    try:
        for fname in os.listdir(sdir):
            if not fname.endswith(".json"):
                continue
            fpath = os.path.join(sdir, fname)
            try:
                with open(fpath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                sessions.append({
                    "id":         data.get("id", fname[:-5]),
                    "title":      data.get("title", "Untitled"),
                    "source":     data.get("source", ""),
                    "created_at": data.get("created_at", ""),
                })
            except Exception:
                continue
    except Exception:
        pass

    # Sort newest-first
    sessions.sort(key=lambda s: s.get("created_at", ""), reverse=True)
    return sessions


def load_session(username: str, session_id: str) -> Optional[dict]:
    """
    Load the full session payload for *username* / *session_id*.
    Returns None if the session file doesn't exist or is corrupt.
    """
    path = _session_path(username, session_id)
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def delete_session(username: str, session_id: str) -> bool:
    """Delete a session. Returns True on success."""
    path = _session_path(username, session_id)
    if os.path.exists(path):
        try:
            os.remove(path)
            return True
        except Exception:
            return False
    return False


def format_date(iso_str: str) -> str:
    """Convert ISO timestamp to a human-readable 'May 22, 2026' string."""
    try:
        dt = datetime.fromisoformat(iso_str)
        return dt.strftime("%b %d, %Y · %I:%M %p")
    except Exception:
        return iso_str
