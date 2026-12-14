from pathlib import Path

required = [
    "agent.yaml", "SOUL.md", "RULES.md", "DUTIES.md", "AGENTS.md",
    "EXPLAINABILITY.md", "README.md", "src/cortexflow/core.py",
    "src/cortexflow/cli.py", "tests/test_core.py",
]
missing = [path for path in required if not Path(path).is_file()]
print({"required_files": len(required), "missing": missing, "ready": not missing})
raise SystemExit(bool(missing))
