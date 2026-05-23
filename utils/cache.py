import os
import json
import hashlib

CACHE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "cache")
os.makedirs(CACHE_DIR, exist_ok=True)

def _get_hash(source: str) -> str:
    """Generate a consistent hash for a given source URL or path."""
    return hashlib.sha256(source.strip().encode('utf-8')).hexdigest()

def get_cached_result(source: str):
    """Retrieve the cached analysis result for a given source, if it exists."""
    cache_path = os.path.join(CACHE_DIR, f"{_get_hash(source)}.json")
    if os.path.exists(cache_path):
        try:
            with open(cache_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return None
    return None

def save_cached_result(source: str, result: dict):
    """Save the analysis result to a cache file."""
    # Exclude non-serializable objects like the RAG chain
    serializable_result = {
        "title": result.get("title"),
        "transcript": result.get("transcript"),
        "summary": result.get("summary"),
        "action_items": result.get("action_items"),
        "key_decisions": result.get("key_decisions"),
        "open_questions": result.get("open_questions"),
    }
    cache_path = os.path.join(CACHE_DIR, f"{_get_hash(source)}.json")
    try:
        with open(cache_path, 'w', encoding='utf-8') as f:
            json.dump(serializable_result, f, indent=4)
    except Exception as e:
        print(f"Failed to cache result: {e}")
