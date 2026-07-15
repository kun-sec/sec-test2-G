#!/usr/bin/env python3
from pathlib import Path

root = Path(__file__).resolve().parent
case_files = [p for p in (root / "cases").rglob("*") if p.is_file()]
errors = []

for path in case_files:
    text = path.read_text(encoding="utf-8", errors="ignore")
    if "Glodon" not in text and "glodon" not in text:
        errors.append(f"Missing keyword: {path.relative_to(root)}")

if errors:
    raise SystemExit("\n".join(errors))

print(f"Validated {len(case_files)} synthetic Glodon leak-test files.")
