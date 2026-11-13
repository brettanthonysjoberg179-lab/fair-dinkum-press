import re

def extract_features(form_string: str) -> dict:
    """Extracts historical features and recent finishes from a form string (e.g. '1x234')."""
    if not form_string:
        return {"last_start_win": False, "recent_finishes": []}
    
    # Clean non-digit/non-x characters
    cleaned = form_string.lower().strip()
    last_char = cleaned[0] if cleaned else ""
    last_start_win = (last_char == '1')

    finishes = []
    for char in cleaned:
        if char.isdigit():
            finishes.append(int(char))
            
    return {
        "last_start_win": last_start_win,
        "recent_finishes": finishes
    }
