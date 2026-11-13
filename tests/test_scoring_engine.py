import pytest
from scripts.racing.scoring_engine import score_runner, get_scoring_rationale

def test_score_runner_weights():
    runner = {
        "name": "Test Horse",
        "recent_form": [1, 2, 1],
        "track_wins": 2,
        "distance_wins": 1,
        "fresh": True,
        "barrier": 3,
        "jockey": "J. McDonald",
        "trainer": "C. Waller"
    }
    score = score_runner(runner, track_condition="Good")
    assert score > 50.0

def test_get_scoring_rationale():
    runner = {
        "name": "Test Horse",
        "recent_form": [1],
        "track_wins": 1,
        "fresh": True,
        "barrier": 2,
        "jockey": "J. McDonald",
        "trainer": "C. Waller"
    }
    rationale = get_scoring_rationale(runner)
    assert len(rationale) > 0
