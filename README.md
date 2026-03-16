# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable.

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the broken app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test.** - Move the logic into `logic_utils.py`.
   - Run `pytest` in your terminal.
   - Keep fixing until all tests pass!

## 📝 Document Your Experience

**Game Purpose**
This is a number guessing game built with Streamlit. The player selects a difficulty (Easy, Normal, or Hard), which sets the secret number range and the number of allowed attempts. The player enters guesses and receives hints ("Go Higher" or "Go Lower") until they either guess correctly or run out of attempts. A score is tracked based on how quickly the player wins.

**Bugs Found**

| # | Bug | Where |
|---|---|---|
| 1 | Hints were backwards — "Go Higher" when guess was too high | `check_guess` in `app.py` / `logic_utils.py` |
| 2 | New Game button did nothing after winning — status was never reset | `app.py` new_game block |
| 3 | Submitting empty input decremented attempts into negatives | `app.py` submit block |
| 4 | Secret cast to `str` on even attempts, breaking win detection | `app.py` submit block |
| 5 | Hard difficulty range (1–50) was easier than Normal (1–100) | `get_range_for_difficulty` |
| 6 | Attempts initialised to `1` but reset to `0` on New Game | `app.py` session state |

**Fixes Applied**

- Swapped the hint messages in `check_guess` so `guess > secret` → "Go LOWER" and `guess < secret` → "Go HIGHER"
- Added `st.session_state.status = "playing"`, `score = 0`, and `history = []` to the New Game reset block
- Moved `attempts += 1` inside the valid-input branch so empty/invalid submissions no longer count
- Removed the `str()` cast on even attempts — `check_guess` now always compares int to int
- Changed Hard difficulty range from `1–50` to `1–200` so it is harder than Normal
- Changed attempts initial value from `1` to `0` to match the New Game reset value
- Refactored all logic functions into `logic_utils.py` and added 10 pytest tests (all passing)

## 📸 Demo

![Winning game screenshot](public/image/sswin.png)

## 🚀 Stretch Features

![Enhanced Game UI screenshot](public/image/sswin.png)


# Problems:

**Bug 1: "New Game" button did not work after winning**
- Expected: After winning, clicking "New Game" should reset the game and start a fresh round with a new secret number.
- What actually happened: The button did nothing — the game stayed on the win screen and could not be restarted without refreshing the page.

**Bug 2: Hints were backwards (Go Lower / Go Higher mismatch)**
- Expected: If my guess was too low, the hint should say "Go Higher." If my guess was too high, it should say "Go Lower."
- What actually happened: The hints were reversed — the game told me to go lower when my number was actually too small, which made it impossible to use the hints correctly.

**Bug 3: Submitting without a number decreased attempts and went negative**
- Expected: If I clicked Submit without entering a number, the game should either ignore the submission or show a warning message.
- What actually happened: The attempt counter still decreased, eventually going into negative numbers, which broke the attempt tracking completely.
