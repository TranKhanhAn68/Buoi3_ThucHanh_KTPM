from src.age_validator import is_valid
import pytest

def test_bva_17_invalid():
    assert not is_valid(17)

def test_bva_19_valid():
    assert is_valid(19)

@pytest.mark.parametrize("age, expected", [
    (17, False),
    (18, True),
    (19, True),
    (64, True),
    (65, True),
    (66, False)
])

def test_boudaries_parametrize(age, expected):
    assert is_valid(age) == expected