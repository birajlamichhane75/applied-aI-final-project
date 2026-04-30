# System Architecture — Game Glitch Investigator

Paste the diagram below into https://mermaid.live to render it interactively.
Export the result as a PNG and save it as `assets/architecture.png`.

> Note: The `\n` inside node labels renders as a line break in most Mermaid
> renderers. If it does not, replace `\n` with `<br/>` in the label text.

```mermaid
flowchart TD
    User --> GameTab
    User --> AITab

    GameTab["🎮 Game Tab\n(app.py)"] --> LogicUtils["⚙️ logic_utils.py\ncheck_guess()\nget_range()"]
    GameTab --> GameLog["📄 logs/game_log.txt"]
    GameTab --> Guardrails["🛡️ Input Guardrails\nvalidate input\nrange check"]

    AITab["🤖 AI Assistant Tab\n(app.py)"] --> RAGEngine["🔍 rag_engine.py\nretrieve()\nask_ai_with_rag()"]
    RAGEngine --> KnowledgeBase["📚 /data/\ngame_help.txt\ndebugging_tips.txt"]
    RAGEngine --> ClaudeAPI["☁️ Claude API\nclaude-sonnet-4-20250514"]
    RAGEngine --> RAGLog["📄 logs/rag_log.txt"]

    TestHarness["🧪 tests/test_harness.py"] --> RAGEngine
    TestHarness --> LogicUtils
    TestHarness --> Report["📊 Pass/Fail Report"]
```
