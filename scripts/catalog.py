"""Regenerate the reviewed capability index. No task text enters this program."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
out = root / "skills/skill-orchestrator/SKILL_CATALOG.json"
rows = {}
for line in (root / "NAVIGATION.md").read_text(encoding="utf8").splitlines():
    cells = [x.strip() for x in line.split("|")]
    if len(cells) != 6 or not cells[4].startswith("[SKILL.md](skills/"):
        continue
    name = cells[1].strip("`")
    if name in rows or cells[4] != f"[SKILL.md](skills/{name}/SKILL.md)":
        raise SystemExit(line)
    rows[name] = cells[3]
allow = json.loads((root / "evals/routing.json").read_text(encoding="utf8"))["skills"]
if sorted(rows) != sorted(allow):
    raise SystemExit("Navigation and approved names differ")
for name in rows:
    head = (root / "skills" / name / "SKILL.md").read_text(encoding="utf8").split("---", 2)[1]
    if f"name: {name}" not in head.splitlines():
        raise SystemExit(name)
text = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
if sys.argv[1:] == ["--write"]:
    out.write_bytes(text.encode())
elif out.read_text(encoding="utf8") != text:
    raise SystemExit("Regenerate with python scripts/catalog.py --write")
print(len(rows), "capabilities")
