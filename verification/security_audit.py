from pathlib import Path
import re

scan_roots = [Path("src"), Path("tests"), Path("tools"), Path("skills")]
patterns = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)\b(api[_-]?key|secret|password)\s*[:=]\s*['\"][^'\"]{8,}"),
]
findings = []
for root in scan_roots:
    if not root.exists():
        continue
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern in patterns:
            if pattern.search(content):
                findings.append(str(path))
                break
print({"scanned_roots": [str(p) for p in scan_roots], "findings": findings, "passed": not findings})
raise SystemExit(bool(findings))
