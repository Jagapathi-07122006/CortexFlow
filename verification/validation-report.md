# Validation Report

This report is a runbook, not a claim that checks have already passed.

Run from the project root:
```bash
python verification/readiness_audit.py
python verification/security_audit.py
PYTHONPATH=src pytest -q
opengap validate -d .
```

Record the actual terminal output and date before marking any check as passed. Local validation does not guarantee external passport approval.
