"""Automated test harness — runs without pytest, prints a pass/fail report."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag_engine import retrieve
from logic_utils import get_range_for_difficulty, check_guess

results = []


def run_test(num, name, func):
    try:
        func()
        results.append((num, "PASS", name))
    except AssertionError as e:
        results.append((num, "FAIL", f"{name} — {e}"))
    except Exception as e:
        results.append((num, "FAIL", f"{name} — {type(e).__name__}: {e}"))


# ── RAG Retrieval Tests ───────────────────────────────────────────────────────

def test1():
    result = retrieve("how do I score points")
    assert "score" in result.lower(), f"Expected 'score' in result, got: {result[:120]}"


def test2():
    result = retrieve("what is binary search strategy")
    assert "binary" in result.lower(), f"Expected 'binary' in result, got: {result[:120]}"


def test3():
    result = retrieve("", top_k=2)
    assert result is not None, "retrieve() returned None on empty query"


# ── Game Logic Tests ──────────────────────────────────────────────────────────

def test4():
    _, message = check_guess(50, 75)
    assert "higher" in message.lower(), f"Expected 'Go Higher' hint, got: {message}"


def test5():
    _, message = check_guess(80, 75)
    assert "lower" in message.lower(), f"Expected 'Go Lower' hint, got: {message}"


def test6():
    _, message = check_guess(75, 75)
    assert "correct" in message.lower() or "win" in message.lower(), (
        f"Expected 'Correct' message, got: {message}"
    )


def test7():
    result = get_range_for_difficulty("Easy")
    assert result == (1, 50), f"Expected (1, 50), got: {result}"


def test8():
    result = get_range_for_difficulty("Hard")
    assert result == (1, 200), f"Expected (1, 200), got: {result}"


# ── Guardrail Tests ───────────────────────────────────────────────────────────

def test9():
    raised = False
    try:
        check_guess("abc", 75)
    except (TypeError, ValueError):
        raised = True
    assert raised, "Expected TypeError or ValueError when passing a string to check_guess"


def test10():
    result = get_range_for_difficulty("Unknown")
    assert result is not None, "get_range_for_difficulty('Unknown') returned None"
    assert len(result) == 2, "Expected a (low, high) tuple"


# ── Run all tests ─────────────────────────────────────────────────────────────

tests = [
    (1,  "RAG retrieval returns score-related content",          test1),
    (2,  "RAG retrieval returns strategy content with 'binary'", test2),
    (3,  "RAG retrieval handles empty query without crashing",   test3),
    (4,  "check_guess(50, 75) indicates Go Higher",              test4),
    (5,  "check_guess(80, 75) indicates Go Lower",               test5),
    (6,  "check_guess(75, 75) indicates Correct",                test6),
    (7,  "get_range_for_difficulty('Easy') returns (1, 50)",     test7),
    (8,  "get_range_for_difficulty('Hard') returns (1, 200)",    test8),
    (9,  "check_guess with string raises TypeError or ValueError", test9),
    (10, "get_range_for_difficulty('Unknown') returns default, not crash", test10),
]

for num, name, func in tests:
    run_test(num, name, func)

passed = sum(1 for _, status, _ in results if status == "PASS")
failed = len(results) - passed

print("=" * 60)
print("TEST HARNESS RESULTS")
print("=" * 60)
for num, status, name in results:
    print(f"Test {num:<3} {status:<5} {name}")
print("=" * 60)
print(f"TOTAL: {passed}/{len(results)} passed | {failed} failed")
print("Average confidence: N/A (logic tests are deterministic)")
print("=" * 60)
