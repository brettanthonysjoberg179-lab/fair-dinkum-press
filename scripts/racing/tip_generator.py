def generate_race_tips(scored_runners: list[dict]) -> dict:
    """Generates Win, Place, Each-Way, Quinella, Exacta, and Trifecta tips from sorted scored runners."""
    sorted_runners = sorted(scored_runners, key=lambda x: x.get("score", 0), reverse=True)
    
    win_pick = sorted_runners[0] if sorted_runners else None
    place_picks = sorted_runners[1:4] if len(sorted_runners) > 1 else []
    
    top_four = sorted_runners[:4] if len(sorted_runners) >= 4 else sorted_runners
    top_numbers = [r.get("number") for r in top_four]
    
    tips = {
        "win": win_pick,
        "place": place_picks,
        "each_way": win_pick,
        "quinella": top_numbers[:2] if len(top_numbers) >= 2 else top_numbers,
        "exacta": {
            "box": top_numbers[:3] if len(top_numbers) >= 3 else top_numbers,
            "description": f"Box {top_numbers[:3]}"
        },
        "trifecta": {
            "key": top_numbers[0] if top_numbers else None,
            "box": top_numbers[:4] if len(top_numbers) >= 4 else top_numbers,
            "description": f"Key #{top_numbers[0] if top_numbers else 1} to win, boxing {top_numbers[:4]}"
        }
    }
    return tips
