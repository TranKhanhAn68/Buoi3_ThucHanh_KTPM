from src.age_validator import is_valid

def test_ep_1_age_10_invalid():
    assert not is_valid(10)

def test_ep_2_age_30_valid():
    assert is_valid(30)

def test_ep_3_age_70_valid():
    assert is_valid(70)

