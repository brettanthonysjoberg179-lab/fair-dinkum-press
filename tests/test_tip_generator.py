import pytest
from scripts.racing.tip_generator import generate_race_tips

def test_generate_race_tips():
    runners = [
        {"name": "Horse A", "score": 85, "number": 1},
        {"name": "Horse B", "score": 75, "number": 2},
        {"name": "Horse C", "score": 65, "number": 3},
        {"name": "Horse D", "score": 50, "number": 4},
    ]
    tips = generate_race_tips(runners)
    assert tips["win"]["number"] == 1
    assert "exacta" in tips
    assert "trifecta" in tips
