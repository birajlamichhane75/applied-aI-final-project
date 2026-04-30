def get_range_for_difficulty(difficulty: str):
    """Return (low, high) inclusive range for a given difficulty."""
    if difficulty == "Easy":
        return 1, 50
    if difficulty == "Normal":
        return 1, 100
    if difficulty == "Hard":
        # FIXME: Logic breaks here — Hard was returning 1-50 which is easier than Normal (1-100)
        # FIX: AI (Claude Code) identified that Hard should have a wider range to be harder.
        # Verified by running test_hard_range_is_harder_than_normal in pytest — test passes.
        return 1, 200
    return 1, 100


def parse_guess(raw: str):
    """
    Parse user input into an int guess.

    Returns: (ok: bool, guess_int: int | None, error_message: str | None)
    """
    # FIX: Refactored from app.py into logic_utils.py using Claude Code Agent mode.
    # AI suggested moving all pure logic functions here so they could be independently tested.
    # Verified by running pytest — parse_guess tests pass for empty, None, and non-numeric input.
    if raw is None:
        return False, None, "Enter a guess."

    if raw == "":
        return False, None, "Enter a guess."

    try:
        if "." in raw:
            value = int(float(raw))
        else:
            value = int(raw)
    except Exception:
        return False, None, "That is not a number."

    return True, value, None


def check_guess(guess, secret):
    """
    Compare guess to secret and return (outcome, message).

    outcome examples: "Win", "Too High", "Too Low"
    """
    if guess == secret:
        return "Win", "🎉 Correct!"

    # FIXME: Logic breaks here — hints were backwards: "Go HIGHER" when guess was too high,
    # and "Go LOWER" when guess was too low. Fixed by swapping the messages.
    # FIX: AI (Claude Code) spotted the swapped return values and corrected them.
    # Verified by running test_check_guess_too_high_message_says_go_lower and
    # test_check_guess_too_low_message_says_go_higher in pytest — both pass.
    if guess > secret:
        return "Too High", "📉 Go LOWER!"
    else:
        return "Too Low", "📈 Go HIGHER!"


def update_score(current_score: int, outcome: str, attempt_number: int):
    """Update score based on outcome and attempt number."""
    # FIX: Refactored from app.py into logic_utils.py using Claude Code Agent mode.
    # AI suggested keeping scoring logic here so it stays testable and separate from UI code.
    if outcome == "Win":
        points = 100 - 10 * (attempt_number + 1)
        if points < 10:
            points = 10
        return current_score + points

    if outcome == "Too High":
        if attempt_number % 2 == 0:
            return current_score + 5
        return current_score - 5

    if outcome == "Too Low":
        return current_score - 5

    return current_score
