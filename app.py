import random
import streamlit as st
# FIX: Refactored all game logic into logic_utils.py using Claude Code Agent mode.
# AI suggested this separation so each function could be unit-tested independently with pytest.
# Verified by running pytest — all 10 tests pass after the refactor.
from logic_utils import get_range_for_difficulty, parse_guess, check_guess, update_score

st.set_page_config(page_title="Glitchy Guesser", page_icon="🎮")

st.title("🎮 Game Glitch Investigator")
st.caption("An AI-generated guessing game. Something is off.")

st.sidebar.header("Settings")

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Easy", "Normal", "Hard"],
    index=1,
)

attempt_limit_map = {
    "Easy": 6,
    "Normal": 8,
    "Hard": 5,
}
attempt_limit = attempt_limit_map[difficulty]

low, high = get_range_for_difficulty(difficulty)

st.sidebar.caption(f"Range: {low} to {high}")
st.sidebar.caption(f"Attempts allowed: {attempt_limit}")

if "secret" not in st.session_state:
    st.session_state.secret = random.randint(low, high)

# FIXME: Logic breaks here — attempts was initialised to 1 but New Game reset it to 0,
# causing the first attempt after a new game to count as attempt 1 but the
# very first game to count starting at 2. Fixed by initialising to 0 everywhere.
# FIX: AI (Claude Code) spotted the inconsistency between the initial value and the reset value.
# Verified manually by playing a full game, winning, clicking New Game, and checking the counter restarted at 0.
if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "status" not in st.session_state:
    st.session_state.status = "playing"

if "history" not in st.session_state:
    st.session_state.history = []

st.subheader("Make a guess")

st.info(
    f"Guess a number between {low} and {high}. "
    f"Attempts left: {attempt_limit - st.session_state.attempts}"
)

with st.expander("Developer Debug Info"):
    st.write("Secret:", st.session_state.secret)
    st.write("Attempts:", st.session_state.attempts)
    st.write("Score:", st.session_state.score)
    st.write("Difficulty:", difficulty)
    st.write("History:", st.session_state.history)

raw_guess = st.text_input(
    "Enter your guess:",
    key=f"guess_input_{difficulty}"
)

col1, col2, col3 = st.columns(3)
with col1:
    submit = st.button("Submit Guess 🚀")
with col2:
    new_game = st.button("New Game 🔁")
with col3:
    show_hint = st.checkbox("Show hint", value=True)

if new_game:
    # FIXME: Logic breaks here — New Game did not reset status, so the "won"/"lost"
    # state persisted and st.stop() fired immediately, making the button appear broken.
    # FIX: AI (Claude Code) identified that status, score, and history also needed resetting.
    # Verified by winning a game then clicking New Game — game restarted correctly every time.
    st.session_state.attempts = 0
    st.session_state.secret = random.randint(low, high)
    st.session_state.score = 0
    st.session_state.status = "playing"
    st.session_state.history = []
    st.success("New game started.")
    st.rerun()

if st.session_state.status != "playing":
    if st.session_state.status == "won":
        st.success("You already won. Start a new game to play again.")
    else:
        st.error("Game over. Start a new game to try again.")
    st.stop()

if submit:
    ok, guess_int, err = parse_guess(raw_guess)

    if not ok:
        # FIXME: Logic breaks here — attempts incremented even on empty/invalid input,
        # causing the counter to go negative. Fixed by only incrementing on valid guesses.
        # FIX: AI (Claude Code) suggested moving the attempts increment inside the valid-input branch.
        # Verified by clicking Submit with an empty field — attempt count no longer decreases.
        st.error(err)
    else:
        st.session_state.attempts += 1
        st.session_state.history.append(guess_int)

        # FIXME: Logic breaks here — secret was cast to str on even attempts, causing
        # int vs str comparisons that broke win detection and hint direction.
        # Fixed by always passing the int secret to check_guess.
        # FIX: AI (Claude Code) removed the even/odd str() conversion entirely.
        # Verified by running test_check_guess_always_works_with_int_secret in pytest — passes.
        outcome, message = check_guess(guess_int, st.session_state.secret)

        if show_hint:
            st.warning(message)

        st.session_state.score = update_score(
            current_score=st.session_state.score,
            outcome=outcome,
            attempt_number=st.session_state.attempts,
        )

        if outcome == "Win":
            st.balloons()
            st.session_state.status = "won"
            st.success(
                f"You won! The secret was {st.session_state.secret}. "
                f"Final score: {st.session_state.score}"
            )
        else:
            if st.session_state.attempts >= attempt_limit:
                st.session_state.status = "lost"
                st.error(
                    f"Out of attempts! "
                    f"The secret was {st.session_state.secret}. "
                    f"Score: {st.session_state.score}"
                )

st.divider()
st.caption("Built by an AI that claims this code is production-ready.")
