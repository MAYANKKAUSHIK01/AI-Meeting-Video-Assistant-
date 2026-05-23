"""
utils/session_manager.py
─────────────────────────────────────────────────────────────────────────────
Persistent login session management for LENS.

Flow:
  1. User logs in → create_token(username) → writes token file → injects
     ?token=<uuid> into the page URL via st.query_params.
  2. On every page load → check_token_login() → reads ?token from URL →
     validates token file (exists + not expired) → silently authenticates.
  3. User logs out → invalidate_current_token() → deletes token file → clears
     query param.

Token files are stored in  <project_root>/session_tokens/<uuid>.json
Each file contains:  {"username": "...", "expires": "<ISO timestamp>"}
TTL: 7 days.
"""

import os
import json
import uuid
from datetime import datetime, timedelta, timezone

import streamlit as st

# ── Paths ─────────────────────────────────────────────────────────────────────
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_TOKENS_DIR = os.path.join(_ROOT, "session_tokens")
os.makedirs(_TOKENS_DIR, exist_ok=True)

_TOKEN_TTL_DAYS = 7
_PARAM_KEY = "token"


# ── Internal helpers ──────────────────────────────────────────────────────────

def _token_path(token: str) -> str:
    return os.path.join(_TOKENS_DIR, f"{token}.json")


def _write_token(token: str, username: str) -> None:
    expires = datetime.now(timezone.utc) + timedelta(days=_TOKEN_TTL_DAYS)
    with open(_token_path(token), "w", encoding="utf-8") as f:
        json.dump(
            {"username": username, "expires": expires.isoformat()},
            f,
            indent=2,
        )


def _read_token(token: str) -> dict | None:
    """Return token payload if valid (exists + not expired), else None."""
    path = _token_path(token)
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        expires = datetime.fromisoformat(data["expires"])
        if datetime.now(timezone.utc) > expires:
            os.remove(path)          # clean up expired token
            return None
        return data
    except Exception:
        return None


def _delete_token(token: str) -> None:
    path = _token_path(token)
    if os.path.exists(path):
        try:
            os.remove(path)
        except Exception:
            pass


# ── Public API ────────────────────────────────────────────────────────────────

def create_token(username: str) -> None:
    """
    Generate a fresh session token for *username*, persist it to disk,
    and inject it into the browser URL via st.query_params.
    Call this immediately after a successful login.
    """
    token = str(uuid.uuid4())
    _write_token(token, username)
    st.query_params[_PARAM_KEY] = token


def check_token_login() -> bool:
    """
    Read the ?token= query param from the current URL.
    If a valid token is found, populate st.session_state with auth info
    and return True.  Otherwise return False.
    Call this at the very top of app.py, before any auth gate.
    """
    token = st.query_params.get(_PARAM_KEY)
    if not token:
        return False
    payload = _read_token(token)
    if payload is None:
        # Token expired or invalid — clean param
        try:
            del st.query_params[_PARAM_KEY]
        except Exception:
            pass
        return False

    # Silently restore the session
    st.session_state.authenticated = True
    st.session_state.username = payload["username"]
    st.session_state["_active_token"] = token
    return True


def invalidate_current_token() -> None:
    """
    Delete the current session token from disk and clear the URL param.
    Call this when the user clicks Logout.
    """
    token = st.session_state.get("_active_token") or st.query_params.get(_PARAM_KEY)
    if token:
        _delete_token(token)
    try:
        del st.query_params[_PARAM_KEY]
    except Exception:
        pass
    st.session_state.pop("_active_token", None)


def purge_expired_tokens() -> None:
    """
    Housekeeping — remove all expired token files.
    Optionally call once at app startup (cheap disk scan).
    """
    try:
        for fname in os.listdir(_TOKENS_DIR):
            if fname.endswith(".json"):
                token_id = fname[:-5]
                _read_token(token_id)   # _read_token deletes expired ones
    except Exception:
        pass
