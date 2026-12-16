# test_pybuddy.py — Automated unit tests runnable with pytest
import pytest
from validation import create_validated_session


def test_create_session_trims_whitespace():
    result = create_validated_session("  Pytest  ", 30)
    assert result == {"topic": "Pytest", "minutes": 30}


def test_empty_topic_raises_value_error():
    with pytest.raises(ValueError, match="Topic cannot be empty"):
        create_validated_session("   ", 30)


def test_negative_minutes_raises_value_error():
    with pytest.raises(ValueError, match="between 1 and 720"):
        create_validated_session("Loops", -5)
