from cortexflow.core import build_plan, validate_items


def sample():
    return [
        {"id": "design", "title": "Design", "depends_on": []},
        {"id": "api", "title": "API", "depends_on": ["design"]},
        {"id": "ui", "title": "UI", "depends_on": ["design"]},
    ]


def test_stable_topological_order():
    result = build_plan(sample())
    assert result["valid"]
    assert result["order"] == ["design", "api", "ui"]


def test_unknown_dependency():
    items = [{"id": "a", "title": "A", "depends_on": ["missing"]}]
    assert any("unknown dependency" in error for error in validate_items(items))


def test_duplicate_id():
    items = [
        {"id": "a", "title": "A", "depends_on": []},
        {"id": "a", "title": "Again", "depends_on": []},
    ]
    assert any("duplicate id" in error for error in validate_items(items))


def test_cycle_detection():
    items = [
        {"id": "a", "title": "A", "depends_on": ["b"]},
        {"id": "b", "title": "B", "depends_on": ["a"]},
    ]
    result = build_plan(items)
    assert not result["valid"]
    assert "cycle" in result["errors"][0]


def test_readiness_uses_completed_ids():
    result = build_plan(sample(), completed_ids=["design"])
    assert result["ready"] == ["design", "api", "ui"]


def test_blocked_items():
    result = build_plan(sample())
    assert result["ready"] == ["design"]
    assert set(result["blocked"]) == {"api", "ui"}
