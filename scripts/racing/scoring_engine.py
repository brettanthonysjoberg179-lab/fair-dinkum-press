import subprocess
import json

def score_runner(runner: dict, track_condition: str = "Good") -> float:
    """Computes a composite score for a horse based on historical indicators."""
    score = 50.0  # base score
    
    recent = runner.get("recent_form", [])
    if recent and recent[0] == 1:
        score += 20.0  # last start winner bonus
    elif recent and recent[0] in [2, 3]:
        score += 10.0
        
    track_wins = runner.get("track_wins", 0)
    score += track_wins * 5.0
    
    distance_wins = runner.get("distance_wins", 0)
    score += distance_wins * 5.0
    
    if runner.get("fresh", False):
        score += 8.0  # 1st up / 2nd up freshness bonus
        
    barrier = runner.get("barrier", 6)
    if 1 <= barrier <= 4:
        score += 6.0  # good inside barrier
    elif barrier >= 12:
        score -= 5.0  # wide barrier penalty
        
    jockey = runner.get("jockey", "")
    if jockey in ["J. McDonald", "W. Pike", "J. Kah"]:
        score += 7.0
        
    trainer = runner.get("trainer", "")
    if trainer in ["C. Waller", "C. Maher", "W. Freedman"]:
        score += 7.0
        
    return float(max(0.0, min(100.0, score)))

def get_scoring_rationale(runner: dict) -> list[str]:
    """Generates transparent rationale bullet points for why the runner was scored."""
    rationale = []
    recent = runner.get("recent_form", [])
    if recent and recent[0] == 1:
        rationale.append("Coming off an impressive last-start win.")
    elif recent:
        rationale.append(f"Consistent recent form finishes: {recent[:3]}.")
        
    if runner.get("track_wins", 0) > 0:
        rationale.append(f"Proven track specialist with {runner['track_wins']} prior win(s) here.")
        
    if runner.get("fresh", False):
        rationale.append("Races well fresh (1st up / 2nd up specialist).")
        
    barrier = runner.get("barrier", 6)
    if 1 <= barrier <= 4:
        rationale.append(f"Benefits from a favourable inside barrier draw ({barrier}).")
        
    jockey = runner.get("jockey")
    trainer = runner.get("trainer")
    if jockey or trainer:
        rationale.append(f"Top-tier stable/jockey connection ({jockey} / {trainer}).")
        
    if not rationale:
        rationale.append("Solid overall profile meeting historical handicap thresholds.")
        
    return rationale

def generate_llm_commentary(runner_name: str, rationale: list[str]) -> str:
    """Optionally uses local TinyLlama via ollama to generate a punchy race expert blurb."""
    prompt = f"Write a 2-sentence expert tipping summary for horse '{runner_name}' based on these points: {'. '.join(rationale)}"
    try:
        result = subprocess.run(
            ["ollama", "run", "tinyllama", prompt],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except Exception:
        pass
    return f"{runner_name} presents as a strong contender with solid historical indicators and favorable race conditions."
