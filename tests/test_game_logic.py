from logic_utils import check_guess, get_range_for_difficulty, parse_guess

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    outcome, _ = check_guess(50, 50)
    assert outcome == "Win"

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    outcome, _ = check_guess(60, 50)
    assert outcome == "Too High"

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    outcome, _ = check_guess(40, 50)
    assert outcome == "Too Low"


# --- Bug fix tests ---

# BUG: Hints were backwards — "Go HIGHER!" when guess was too high
def test_check_guess_too_high_message_says_go_lower():
    outcome, message = check_guess(80, 50)
    assert outcome == "Too High"
    assert "LOWER" in message, f"Expected 'LOWER' in hint but got: {message}"

# BUG: Hints were backwards — "Go LOWER!" when guess was too low
def test_check_guess_too_low_message_says_go_higher():
    outcome, message = check_guess(20, 50)
    assert outcome == "Too Low"
    assert "HIGHER" in message, f"Expected 'HIGHER' in hint but got: {message}"

# BUG: Secret was cast to str on even attempts, breaking int vs str comparison
def test_check_guess_always_works_with_int_secret():
    # Should never raise TypeError or return wrong result due to type mismatch
    outcome, _ = check_guess(50, 50)
    assert outcome == "Win"
    outcome, _ = check_guess(60, 50)
    assert outcome == "Too High"
    outcome, _ = check_guess(40, 50)
    assert outcome == "Too Low"

# BUG: Hard difficulty returned 1-50, which is easier than Normal (1-100)
def test_hard_range_is_harder_than_normal():
    _, normal_high = get_range_for_difficulty("Normal")
    _, hard_high = get_range_for_difficulty("Hard")
    assert hard_high > normal_high, (
        f"Hard range (1-{hard_high}) should be larger than Normal (1-{normal_high})"
    )

# BUG: Empty input still decremented attempts — parse_guess must reject empty strings
def test_parse_guess_rejects_empty_string():
    ok, value, err = parse_guess("")
    assert ok is False
    assert value is None
    assert err is not None

# BUG: None input crashed instead of returning a friendly error
def test_parse_guess_rejects_none():
    ok, value, err = parse_guess(None)
    assert ok is False
    assert value is None

# BUG: Non-numeric input should be rejected cleanly, not raise an exception
def test_parse_guess_rejects_non_numeric():
    ok, value, err = parse_guess("abc")
    assert ok is False
    assert value is None
    assert err is not None
