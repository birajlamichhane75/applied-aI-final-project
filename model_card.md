# Model Card — Game Glitch Investigator AI Assistant

## Model Details

- **Model used:** claude-sonnet-4-20250514 via Anthropic API
- **Access method:** RAG pipeline (`rag_engine.py`)
- **Knowledge base:** `/data/game_help.txt`, `/data/debugging_tips.txt`

---

## Intended Use

This AI assistant is designed to help players understand game rules,
scoring, and strategy. It is not intended for use outside this game context.

---

## Limitations and Biases

- The knowledge base is small and manually written, so answers are limited
  to what is in the `/data` files.
- Keyword-based retrieval may miss relevant chunks if the player uses
  different wording than what is in the documents.
- The AI may occasionally produce confident-sounding answers even when
  the retrieved context is only partially relevant.

---

## Misuse Prevention

- The system prompt explicitly limits the AI to game-related topics.
- All queries and responses are logged for review.
- No user personal data is collected or stored.

---

## Testing Results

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

[INSERT YOUR ACTUAL TEST HARNESS RESULTS HERE]

---

## AI Collaboration Notes

During this project, AI was used to:

- Generate boilerplate code for the RAG engine and test harness
- Suggest the keyword-scoring approach for retrieval

**One helpful suggestion:** [INSERT ONE EXAMPLE where Claude gave you a
good suggestion during development]

**One flawed suggestion:** [INSERT ONE EXAMPLE where Claude gave you
wrong or unhelpful code that you had to fix]

---

## What Surprised Me

[INSERT 2-3 sentences about unexpected AI behavior you noticed during testing]
