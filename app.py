import random
import os
import datetime
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
from logic_utils import get_range_for_difficulty, parse_guess, check_guess, update_score
from rag_engine import ask_ai_with_rag, retrieve

load_dotenv()

BASE_DIR = Path(__file__).parent
LOGS_DIR = BASE_DIR / "logs"

st.set_page_config(page_title="Game Glitch Investigator", page_icon="🎮")
st.title("🎮 Game Glitch Investigator")
st.caption("A number guessing game with a RAG-powered AI Help Assistant.")

st.sidebar.header("Settings")
difficulty = st.sidebar.selectbox("Difficulty", ["Easy", "Normal", "Hard"], index=1)

attempt_limit_map = {"Easy": 10, "Normal": 7, "Hard": 5}
attempt_limit = attempt_limit_map[difficulty]
low, high = get_range_for_difficulty(difficulty)

st.sidebar.caption(f"Range: {low} to {high}")
st.sidebar.caption(f"Attempts allowed: {attempt_limit}")

if "secret" not in st.session_state:
    st.session_state.secret = random.randint(low, high)
if "attempts" not in st.session_state:
    st.session_state.attempts = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "status" not in st.session_state:
    st.session_state.status = "playing"
if "history" not in st.session_state:
    st.session_state.history = []
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


def _log_guess(diff, guess, secret, result, attempts_left):
    LOGS_DIR.mkdir(exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOGS_DIR / "game_log.txt", "a", encoding="utf-8") as f:
        f.write(
            f"[{timestamp}] difficulty={diff} | guess={guess} | "
            f"secret={secret} | result={result} | attempts_left={attempts_left}\n"
        )


def _log_error(message):
    LOGS_DIR.mkdir(exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOGS_DIR / "error_log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] ERROR: {message}\n")


tab1, tab2, tab3 = st.tabs(["🎮 Play Game", "🤖 AI Assistant", "🐛 Debug Info"])

# ── Tab 1: Play Game ──────────────────────────────────────────────────────────
with tab1:
    st.subheader("Make a guess")

    attempts_left = attempt_limit - st.session_state.attempts
    st.info(f"Guess a number between {low} and {high}. Attempts left: {attempts_left}")

    col1, col2 = st.columns(2)
    with col1:
        new_game = st.button("New Game 🔁")
    with col2:
        show_hint = st.checkbox("Show hint", value=True)

    if new_game:
        st.session_state.attempts = 0
        st.session_state.secret = random.randint(low, high)
        st.session_state.score = 0
        st.session_state.status = "playing"
        st.session_state.history = []
        st.success("New game started.")
        st.rerun()

    if st.session_state.status != "playing":
        if st.session_state.status == "won":
            st.success("You already won! Start a new game to play again.")
        else:
            st.error("Game over. Start a new game to try again.")
    else:
        raw_guess = st.text_input(
            "Enter your guess:", key=f"guess_input_{difficulty}"
        )
        submit = st.button("Submit Guess 🚀")

        if submit:
            if not raw_guess or raw_guess.strip() == "":
                st.warning("Please enter a number before submitting.")
            else:
                ok, guess_int, err = parse_guess(raw_guess)
                if not ok:
                    st.warning("That's not a valid number. Try again.")
                elif guess_int < low or guess_int > high:
                    st.warning(f"Please enter a number between {low} and {high}.")
                else:
                    st.session_state.attempts += 1
                    st.session_state.history.append(guess_int)

                    outcome, message = check_guess(guess_int, st.session_state.secret)

                    if outcome == "Win":
                        log_result = "Correct"
                    elif outcome == "Too High":
                        log_result = "Go Lower"
                    else:
                        log_result = "Go Higher"

                    remaining = attempt_limit - st.session_state.attempts
                    _log_guess(difficulty, guess_int, st.session_state.secret, log_result, remaining)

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
                    elif st.session_state.attempts >= attempt_limit:
                        st.session_state.status = "lost"
                        st.error(
                            f"Out of attempts! The secret was {st.session_state.secret}. "
                            f"Score: {st.session_state.score}"
                        )

    if st.session_state.history:
        st.divider()
        st.write("Your guesses so far:", st.session_state.history)

# ── Tab 2: AI Assistant ───────────────────────────────────────────────────────
with tab2:
    st.subheader("🤖 AI Help Assistant")
    st.caption("Ask me anything about game rules, strategy, or scoring.")

    if st.session_state.chat_history:
        st.write("**Recent conversations:**")
        for exchange in st.session_state.chat_history[-5:]:
            st.markdown(f"**Q:** {exchange['question']}")
            st.markdown(f"**A:** {exchange['answer']}")
            st.divider()

    question = st.text_input("Ask me anything about the game...", key="ai_question")
    ask_button = st.button("Submit", key="ai_submit")

    if ask_button:
        if not question or question.strip() == "":
            st.warning("Please type a question first.")
        elif len(question.strip()) < 3:
            st.warning("Question is too short. Please be more specific.")
        else:
            api_key = os.environ.get("ANTHROPIC_API_KEY")
            if not api_key:
                st.warning(
                    "Add your ANTHROPIC_API_KEY to a .env file to use the AI Assistant."
                )
            else:
                try:
                    response, context = ask_ai_with_rag(question, api_key)
                    st.info(response)
                    with st.expander("📚 Sources used by AI"):
                        st.text(context)
                    st.session_state.chat_history.append(
                        {"question": question, "answer": response}
                    )
                except Exception as e:
                    st.error("AI Assistant is unavailable right now.")
                    _log_error(str(e))

# ── Tab 3: Debug Info ─────────────────────────────────────────────────────────
with tab3:
    st.subheader("🐛 Developer Debug Info")
    st.write("Secret:", st.session_state.secret)
    st.write("Attempts:", st.session_state.attempts)
    st.write("Score:", st.session_state.score)
    st.write("Status:", st.session_state.status)
    st.write("Difficulty:", difficulty)
    st.write("History:", st.session_state.history)

st.divider()
st.caption("Built as an Applied AI System for a final project.")
