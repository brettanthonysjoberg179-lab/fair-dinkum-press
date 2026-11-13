import pytest
from scripts.racing.form_parser import extract_features

def test_extract_features_last_start_winner():
    form_string = "1x234"
    features = extract_features(form_string)
    assert features["last_start_win"] is True
    assert features["recent_finishes"] == [1, 2, 3, 4]
