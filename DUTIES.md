# Duties

## Maker
- Parse structured work items.
- Build a dependency graph.
- Produce a stable topological order when the graph is valid.
- Summarize blocked and ready work items.

## Checker
- Validate unique identifiers.
- Validate dependency references.
- Detect dependency cycles.
- Check that every planned item is represented exactly once.
- Report validation errors without modifying the source input.
