from collections import deque


def validate_items(items):
    errors = []
    if not isinstance(items, list):
        return ["items must be a list"]

    seen = set()
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            errors.append(f"item at index {index} must be an object")
            continue
        item_id = item.get("id")
        title = item.get("title")
        deps = item.get("depends_on", [])
        if not isinstance(item_id, str) or not item_id.strip():
            errors.append(f"item at index {index} has an invalid id")
            continue
        if item_id in seen:
            errors.append(f"duplicate id: {item_id}")
        seen.add(item_id)
        if not isinstance(title, str) or not title.strip():
            errors.append(f"item {item_id} has an invalid title")
        if not isinstance(deps, list) or any(not isinstance(dep, str) for dep in deps):
            errors.append(f"item {item_id} has invalid depends_on; expected a list of strings")

    known = {item.get("id") for item in items if isinstance(item, dict) and isinstance(item.get("id"), str)}
    for item in items:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str):
            continue
        deps = item.get("depends_on", [])
        if isinstance(deps, list):
            for dep in deps:
                if isinstance(dep, str) and dep not in known:
                    errors.append(f"unknown dependency '{dep}' referenced by '{item['id']}'")
    return errors


def build_plan(items, completed_ids=None):
    completed_ids = set(completed_ids or [])
    errors = validate_items(items)
    if errors:
        return {"valid": False, "errors": errors, "order": [], "ready": [], "blocked": []}

    by_id = {item["id"]: item for item in items}
    indegree = {item["id"]: len(set(item.get("depends_on", []))) for item in items}
    dependents = {item["id"]: [] for item in items}
    for item in items:
        for dep in set(item.get("depends_on", [])):
            dependents[dep].append(item["id"])

    queue = deque(item["id"] for item in items if indegree[item["id"]] == 0)
    order = []
    while queue:
        current = queue.popleft()
        order.append(current)
        for child in dependents[current]:
            indegree[child] -= 1
            if indegree[child] == 0:
                queue.append(child)

    if len(order) != len(items):
        cyclic = [item_id for item_id, degree in indegree.items() if degree > 0]
        return {
            "valid": False,
            "errors": ["dependency cycle detected involving: " + ", ".join(cyclic)],
            "order": [],
            "ready": [],
            "blocked": cyclic,
        }

    ready, blocked = [], []
    for item in items:
        deps = set(item.get("depends_on", []))
        if deps.issubset(completed_ids):
            ready.append(item["id"])
        else:
            blocked.append(item["id"])

    return {
        "valid": True,
        "errors": [],
        "order": order,
        "ready": ready,
        "blocked": blocked,
        "items": [{"id": item_id, "title": by_id[item_id]["title"]} for item_id in order],
    }
