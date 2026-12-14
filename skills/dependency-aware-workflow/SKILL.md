---
name: dependency-aware-workflow
description: Build and validate transparent task dependency plans from supplied work items.
---

# Dependency-aware workflow

1. Read only the supplied work-item records.
2. Confirm each item has a unique non-empty ID and title.
3. Confirm dependency references point to known IDs.
4. Detect cycles before presenting an execution order.
5. If valid, provide the stable topological order.
6. Use the explicit completed-ID list to report ready and blocked items.
7. State that planning does not execute the tasks.
