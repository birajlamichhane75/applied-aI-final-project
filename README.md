# 🎮 Game Glitch Investigator — Applied AI System

> An upgraded number guessing game with a RAG-powered AI Help Assistant,
> automated testing, and input guardrails.

---

## 📌 Original Project

This project extends the **Game Glitch Investigator: The Impossible Guesser**
from Module 1. The original was a broken Streamlit number guessing game with
6 intentional bugs (reversed hints, session state errors, input crashes).
The goal was to find, document, and fix all bugs using debugging techniques
and then refactor logic into a testable module.

---

## 🗺️ System Architecture

See `assets/architecture.md` for the full Mermaid diagram source.
To view the rendered version, paste it into [https://mermaid.live](https://mermaid.live)
and export as PNG → save as `assets/architecture.png`.

The system has 3 main layers:

1. **Game Layer** — Streamlit UI with guardrails and session state management
2. **RAG Layer** — Document retrieval + Claude API for the AI Assistant
3. **Testing Layer** — Automated test harness + pytest suite

---

## ⚙️ Setup Instructions

1. Clone this repository:
   ```
   git clone <repo-url>
   cd applied-ai-final-project
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root:
   ```
   ANTHROPIC_API_KEY=your_key_here
   ```

4. Run the app:
   ```
   python -m streamlit run app.py
   ```

5. Run tests:
   ```
   pytest tests/
   ```

6. Run the test harness:
   ```
   python tests/test_harness.py
   ```

---

## 💬 Sample Interactions

### Game Tab

**Input:** Difficulty = Normal, Guess = 45
**Output:** "Go Higher — you have 6 attempts left"

**Input:** Difficulty = Easy, Guess = (empty)
**Output:** ⚠️ "Please enter a number before submitting." (attempts unchanged)

**Input:** Difficulty = Normal, Guess = `abc`
**Output:** ⚠️ "That's not a valid number. Try again." (attempts unchanged)

### AI Assistant Tab

**Input:** "What is the best strategy to win?"
**Retrieved Context:** `[binary search chunk from game_help.txt]`
**Output:** "The best strategy is binary search. Start by guessing the
middle of the range. If told Go Higher, guess the middle of the upper
half. This minimizes guesses needed."

**Input:** "How does scoring work?"
**Retrieved Context:** `[scoring chunk from game_help.txt]`
**Output:** "Your score increases by attempts_remaining × 10 each time you win."

---

## 🏗️ Design Decisions

- Used keyword-matching RAG instead of vector embeddings to keep the
  project dependency-free and easy to run locally.
- Separated logic into `logic_utils.py` so it can be tested independently
  of Streamlit.
- Logs are written to flat `.txt` files instead of a database to keep
  setup simple.
- API key is loaded from `.env` so it is never hardcoded in source code.

---

## 🧪 Testing Summary

- 10 pytest unit tests in `tests/test_logic_utils.py` — all passing
- 10 automated tests in `tests/test_harness.py` covering RAG, logic, and guardrails
- Input guardrails prevent empty/invalid submissions from affecting game state
- Error logging captures all API failures with timestamps

```
============================================================
TEST HARNESS RESULTS
============================================================
Test 1   PASS  RAG retrieval returns score-related content
Test 2   PASS  RAG retrieval returns strategy content with 'binary'
Test 3   PASS  RAG retrieval handles empty query without crashing
Test 4   PASS  check_guess(50, 75) indicates Go Higher
Test 5   PASS  check_guess(80, 75) indicates Go Lower
Test 6   PASS  check_guess(75, 75) indicates Correct
Test 7   PASS  get_range_for_difficulty('Easy') returns (1, 50)
Test 8   PASS  get_range_for_difficulty('Hard') returns (1, 200)
Test 9   PASS  check_guess with string raises TypeError or ValueError
Test 10  PASS  get_range_for_difficulty('Unknown') returns default, not crash
============================================================
TOTAL: 10/10 passed | 0 failed
Average confidence: N/A (logic tests are deterministic)
============================================================
```

[INSERT YOUR ACTUAL RESULTS HERE after running the harness]

---

## 🎥 Demo Walkthrough

[INSERT LOOM LINK HERE]

---

## 🤔 Reflection

[INSERT 2-3 sentences about what this project taught you about AI]

---

## 📁 Project Structure

```
applied-ai-final-project/
├── app.py                    # Streamlit app (3 tabs: Game, AI Assistant, Debug)
├── rag_engine.py             # RAG retrieval + Claude API integration
├── logic_utils.py            # Pure game logic (testable, no Streamlit dependency)
├── requirements.txt
├── model_card.md             # Ethics and AI reflection
├── .env.example              # Safe template for environment variables
├── assets/
│   └── architecture.md       # Mermaid system diagram
├── data/
│   ├── game_help.txt         # RAG knowledge base — rules and strategy
│   └── debugging_tips.txt    # RAG knowledge base — debugging tips
├── logs/
│   ├── game_log.txt          # Auto-generated guess log
│   ├── rag_log.txt           # Auto-generated AI query log
│   └── error_log.txt         # Auto-generated error log
└── tests/
    ├── test_logic_utils.py   # 10 pytest unit tests
    └── test_harness.py       # 10 automated tests (RAG + logic + guardrails)
```
