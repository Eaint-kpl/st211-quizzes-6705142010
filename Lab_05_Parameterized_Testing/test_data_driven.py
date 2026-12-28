import json
import pytest
from pathlib import Path


def load_cases():
    with open(Path(__file__).with_name("test_cases.json")) as f:
        data = json.load(f)
    return [(case["input"], case["expected"]) for case in data]


@pytest.mark.parametrize("text,expected", load_cases())
def test_uppercase(text, expected):
    assert text.upper() == expected
