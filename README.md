# CortexFlow

CortexFlow converts a user-supplied list of work items into a dependency-aware workflow plan.

## Features
- Validates work-item identifiers and dependency references.
- Produces a stable topological order when dependencies are valid and acyclic.
- Detects missing dependencies and cycles.
- Reports items ready to start based on an explicit completed-ID list.

## Input format
```json
{
  "items": [
    {"id": "design", "title": "Design the interface", "depends_on": []},
    {"id": "api", "title": "Build the API", "depends_on": ["design"]},
    {"id": "ui", "title": "Build the UI", "depends_on": ["design"]}
  ],
  "completed_ids": ["design"]
}
```

## Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m cortexflow.cli examples/workflow.json
```

## Scope
This project plans and validates dependencies only. It does not execute tasks or connect to external services.
