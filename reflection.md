# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

- What did the game look like the first time you ran it?
  - The game looked like a number guessing game at first. It showed a difficulty selector, a number input, and a submit button, but several things did not work correctly right away.

- List at least two concrete bugs you noticed at the start

  **Bug 1: "New Game" button did not work after winning**
  - Expected: After winning, clicking "New Game" should reset the game and start a fresh round with a new secret number.
  - What actually happened: The button did nothing — the game stayed on the win screen and could not be restarted without refreshing the page.

  **Bug 2: Hints were backwards (Go Lower / Go Higher mismatch)**
  - Expected: If my guess was too low, the hint should say "Go Higher." If my guess was too high, it should say "Go Lower."
  - What actually happened: The hints were reversed — the game told me to go lower when my number was actually too small, which made it impossible to use the hints correctly.

  **Bug 3: Submitting without a number decreased attempts and went negative**
  - Expected: If I clicked Submit without entering a number, the game should either ignore the submission or show a warning message.
  - What actually happened: The attempt counter still decreased, eventually going into negative numbers, which broke the attempt tracking completely.
 

---

## 2. How did you use AI as a teammate?

- Which AI tools did you use on this project?
  - I used Claude Code (Anthropic) in Agent mode throughout this project to read the code, identify bugs, apply fixes, and generate pytest cases.

- **Correct AI suggestion — refactoring logic into `logic_utils.py`**
  - What the AI suggested: Claude Code recommended moving all pure logic functions (`check_guess`, `parse_guess`, `get_range_for_difficulty`, `update_score`) out of `app.py` and into `logic_utils.py` so they could be tested independently without running Streamlit.
  - Was it correct? Yes — this was the right approach. Keeping logic separate from UI code is a standard best practice.
  - How I verified it: After the refactor I ran `pytest tests/test_game_logic.py -v` and all 10 tests passed, confirming the functions work correctly in isolation.

- **Incorrect / misleading AI suggestion — the original `check_guess` string fallback**
  - What the AI (that originally wrote the broken app) suggested: The original code cast the secret to `str` on every even attempt and added a `TypeError` fallback inside `check_guess` to handle string vs int comparison. The comment implied this was intentional handling for "edge cases."
  - Was it correct? No — it was misleading. The string conversion was the root cause of the broken win detection and inconsistent hints, not a safety net. Comparing `"50" > 50` in Python raises a `TypeError`, so the fallback never actually helped and disguised the real bug.
  - How I verified it: I removed the `str()` conversion entirely and ran `test_check_guess_always_works_with_int_secret` in pytest. The test passed cleanly, proving the fallback was never needed.

---

## 3. Debugging and testing your fixes

- **How did I decide whether a bug was really fixed?**
  - I used two methods together: manual testing in the browser and automated pytest checks. A bug was only considered fixed when both confirmed the correct behaviour — the game acted as expected in the UI and the relevant pytest test passed.

- **pytest test — backwards hints bug**
  - I wrote `test_check_guess_too_high_message_says_go_lower` and `test_check_guess_too_low_message_says_go_higher` in `tests/test_game_logic.py`. Before the fix, these tests would have failed because the original code returned `"Go HIGHER!"` when the guess was too high. After swapping the messages in `check_guess`, both tests passed, confirming the hint direction was correct.

- **pytest test — empty input decrements attempts**
  - I wrote `test_parse_guess_rejects_empty_string` to confirm that submitting an empty string returns `ok=False` without touching the attempt counter. This test passed after moving `attempts += 1` inside the valid-input branch in `app.py`.

- **Manual test — New Game button**
  - I played the game to a win, then clicked "New Game." Before the fix the page stayed frozen on the win screen. After adding `st.session_state.status = "playing"` to the reset block, clicking New Game immediately started a fresh round — confirmed visually in the browser.

- **Did AI help design the tests?**
  - Yes. Claude Code generated all 7 bug-fix tests, mapping each test directly to a specific bug it had identified in the code. I reviewed each test to make sure the assertion matched the expected correct behaviour, then ran `pytest -v` to confirm all 10 tests passed.

---

## 4. What did you learn about Streamlit and state?

- **Why did the secret number keep changing in the original app?**
  - Every time the player clicked Submit, Streamlit re-ran the entire `app.py` script from top to bottom. Because the original code used `secret = random.randint(low, high)` outside of a session state check, it generated a brand new secret number on every rerun. So the number the player was guessing against was different on every single click, making it impossible to win.

- **How would you explain Streamlit reruns and session state to a friend?**
  - Imagine every time you click a button on a webpage, the whole page reloads from scratch and forgets everything. That is what Streamlit does — every interaction triggers a full script rerun. `st.session_state` is like a small notepad that survives those reloads. You write a value to it once (using `if "key" not in st.session_state`) and from then on Streamlit remembers it across reruns instead of recalculating it every time.

- **What change finally gave the game a stable secret number?**
  - Wrapping the secret number generation in `if "secret" not in st.session_state` made it stable. This check means the random number is only generated once — the very first time the page loads. On every subsequent rerun, Streamlit finds the key already in session state and skips the `random.randint` call entirely, keeping the same secret for the whole game.

---

## 5. Looking ahead: your developer habits

- **One habit to reuse in future projects:**
  - Writing pytest tests that directly target each bug before closing it out. This project showed me that a test is the only way to be certain a fix works — manual testing alone can miss edge cases. I will write at least one test per bug fix in future labs so regressions are caught automatically.

- **One thing to do differently next time:**
  - Next time I would verify AI-generated code by reading it line by line before running it, rather than running it first and debugging later. The original broken app had misleading comments (like the `TypeError` fallback) that made the bugs harder to spot. Reading first means I catch those issues before they waste testing time.

- **How this project changed the way I think about AI-generated code:**
  - Before this project I assumed AI-generated code was either correct or obviously broken. This project showed me that AI can write code that looks reasonable and even has comments explaining its logic, but still contains subtle bugs that only surface under specific conditions. AI is a useful first draft, not a finished product — it always needs a human to review, test, and verify it.
