"""Show the decision fields an agent receives, using a synthetic retrieval hit.

Run in the MemOS development environment, from the repository root:
    python examples/project_memory/decision_trace.py

No LLM, network request, database, or project credentials are needed.
The fixture supplies the relationships. This checks the response shape only.

Sample output (without environment logs):
[2026-01-02T10:00:00+00:00 | Bo | active] timeout = 90s
[2026-01-01T10:00:00+00:00 | Alice | archived] timeout = 60s
[2026-01-03T10:00:00+00:00 | Chen | conflict] timeout = 120s
Change reason: Cold start took 75s
"""

from memos.api.product_models import SearchResponse
from memos.project_memory.retrieval import chronological_decisions


def record(day: int, user: str, seconds: int) -> dict:
    return {
        "id": f"d{day}",
        "space_id": "example",
        "topic_ids": ["startup"],
        "chat_time": f"2026-01-{day:02d}T10:00:00+00:00",
        "create_time": f"2026-01-{day:02d}",
        "user_ids": [user],
        "sources": [],
        "content": f"timeout = {seconds}s",
        "relativity": 0.9,
    }


def main() -> None:
    original = record(1, "Alice", 60)
    original.update(reason="Cold start took 75s", change_sources=[])
    revised = record(2, "Bo", 90)
    revised["history"] = [original]
    revised["conflicts"] = [record(3, "Chen", 120)]
    data = {
        "decisions": chronological_decisions([revised]),
        "topics": [],
        "experiences": [],
        "timelines": [],
        "episodes": [],
        "messages": [],
    }
    response = SearchResponse.model_validate(
        {"code": 200, "message": "ok", "data": {"project_mem": data}}
    )
    current, disputed = response.model_dump()["data"]["project_mem"]["decisions"]
    (previous,) = current["history"]
    assert current["content"].endswith("| Bo | active] timeout = 90s")
    assert previous["content"].endswith("| Alice | archived] timeout = 60s")
    assert previous["reason"] == "Cold start took 75s"
    assert disputed["content"].endswith("| Chen | conflict] timeout = 120s")
    for row in (current, previous, disputed):
        print(row["content"])
    print("Change reason:", previous["reason"])


if __name__ == "__main__":
    main()
