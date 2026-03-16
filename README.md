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

- [ ] Describe the game's purpose.
- [ ] Detail which bugs you found.
- [ ] Explain what fixes you applied.

## 📸 Demo

- [ ] [Insert a screenshot of your fixed, winning game here]

## 🚀 Stretch Features

- [ ] [If you choose to complete Challenge 4, insert a screenshot of your Enhanced Game UI here]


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
