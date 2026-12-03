"""Offline structural validation; does not invoke a model."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = {"quick", "deep", "context", "engineering", "diagnosis"}


def validate(root=ROOT):
    errors = []
    skill = root / "skills" / "intelligent-prompt-architect" / "SKILL.md"
    if not skill.is_file():
        return ["Missing SKILL.md"]
    doc = skill.read_text(encoding="utf-8")
    pieces = doc.split("---\n", 2)
    if len(pieces) != 3 or pieces[0] != "":
        return ["Missing frontmatter"]
    # Deliberately validate the simple frontmatter format used by this repo,
    # not arbitrary YAML documents.
    meta = dict(re.findall(r"^([a-z-]+):\s*(.+)$", pieces[1], re.M))
    name = meta.get("name", "")
    if name != skill.parent.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("Invalid skill name or directory mismatch")
    if not 0 < len(meta.get("description", "")) <= 1024:
        errors.append("Invalid description")
    if len(doc.splitlines()) > 500:
        errors.append("Core instructions exceed 500 lines")
    for ref in re.findall(r"\]\(([^)]+)\)", pieces[2]):
        if "://" in ref or ref.startswith("#"):
            continue
        path = (skill.parent / ref).resolve()
        if not path.is_relative_to(skill.parent.resolve()) or not path.is_file():
            errors.append(f"Missing or external skill reference: {ref}")
    for file in ["README.md", "README.zh-CN.md", "LICENSE", "evals/README.md"]:
        if not (root / file).is_file():
            errors.append(f"Missing {file}")
    try:
        cases = json.loads((root / "evals/cases.json").read_text(encoding="utf-8"))
        if not isinstance(cases, list) or not cases:
            raise ValueError("cases must be a nonempty list")
        ids, modes = set(), set()
        for case in cases:
            if not isinstance(case, dict):
                raise ValueError("case must be an object")
            ident = case.get("id")
            if not isinstance(ident, str) or not ident or ident in ids:
                errors.append(f"Invalid or duplicate id: {ident}")
            ids.add(ident)
            mode = case.get("mode")
            modes.add(mode)
            if mode not in MODES:
                errors.append(f"Invalid mode in {ident}")
            if any(not isinstance(case.get(k), str) or not case[k].strip() for k in ("input", "context")):
                errors.append(f"Missing text in {ident}")
            criteria = case.get("criteria")
            if not isinstance(criteria, list) or not criteria or any(not isinstance(c, str) or not c.strip() for c in criteria):
                errors.append(f"Invalid criteria in {ident}")
        if modes != MODES:
            errors.append("Cases do not cover all five modes")
    except (OSError, ValueError, TypeError) as exc:
        errors.append(f"Invalid eval cases: {exc}")
    return errors


if __name__ == "__main__":
    errors = validate()
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print("PASS: skill structure, reference links and eval fixtures. No model executed.")
