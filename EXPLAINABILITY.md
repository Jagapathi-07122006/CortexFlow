# Explainability

## Decision / Reasoning
CortexFlow uses deterministic graph planning. Each work item is represented by an identifier, a title, and zero or more dependency identifiers. A dependency means the referenced item must be completed before the current item can begin.

The planner first validates the input structure and identifier uniqueness. It then checks that every dependency points to a known item. For valid references, it computes a topological order using a stable queue: items with no remaining prerequisites are selected in their original input order. As an item is selected, it is removed from the remaining prerequisite sets of dependent items. If not all items can be selected, the remaining graph contains a cycle and no executable order is returned.

The readiness summary labels an item as ready when it has no dependencies or all of its dependencies appear in the supplied completed-ID set. It does not infer completion from task names or statuses.

## Inputs / Data sources
The only data source is the JSON-like list supplied by the caller. Each record must contain:
- `id`: a non-empty unique string.
- `title`: a non-empty string.
- `depends_on`: an optional list of string identifiers.

An optional `completed_ids` list is used only for readiness reporting. No network, filesystem, calendar, issue tracker, or external project-management data is accessed.

## Implementation
- `src/cortexflow/core.py` validates work items, builds dependency relationships, performs stable topological sorting, and computes readiness summaries.
- `src/cortexflow/cli.py` reads a JSON input file and prints a JSON plan.
- `tests/test_core.py` covers valid ordering, missing references, duplicate identifiers, cycles, and readiness.
- `tools/*.yaml` describe the three agent-facing operations.
- `skills/dependency-aware-workflow/SKILL.md` documents the intended workflow.

## Limits / Known issues
CortexFlow is a local deterministic prototype. It does not execute tasks, estimate durations, assign people, prioritize by business value, synchronize with external tools, or use an LLM. A dependency supplied by the user may be incorrect; the agent cannot independently verify real-world project relationships. The stable order is a valid dependency order, not a claim about optimal scheduling.
