#!/usr/bin/env python3
"""Check every guide in this repo: <skill>/guides/<id>/guide.json.

    python3 marin-chat/scripts/check_guides.py [repo folder]

Exits 1 on a problem. A review date in the past only warns. Uses only the Python standard library.
"""
from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path

SCHEMA = Path(__file__).resolve().parents[1] / "schema/guide.schema.json"
PROMPT_LIMIT = 7000  # so a prompt pastes cleanly, with room for the person's material
INCLUDE = re.compile(r"^<!-- include: (\S+) -->$", re.M)
TYPES = {"object": dict, "array": list, "string": str}


def validate(schema: dict, value, where: str = "guide") -> list[str]:
    """The parts of JSON Schema that guide.schema.json uses."""
    kind = schema.get("type")
    if kind and not isinstance(value, TYPES[kind]):
        return [f"{where}: must be {kind}"]
    found = []
    if "const" in schema and value != schema["const"]:
        found.append(f"{where}: must be {schema['const']!r}")
    if "enum" in schema and value not in schema["enum"]:
        found.append(f"{where}: must be one of {', '.join(schema['enum'])}")
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            found.append(f"{where}: is empty")
        if len(value) > schema.get("maxLength", len(value)):
            found.append(f"{where}: is longer than {schema['maxLength']} characters")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            found.append(f"{where}: {value!r} does not match {schema['pattern']}")
        if "not" in schema and re.search(schema["not"]["pattern"], value):
            found.append(f"{where}: must not contain {schema['not']['pattern']!r}")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            found.append(f"{where}: needs at least {schema['minItems']} item")
        for i, item in enumerate(value):
            found += validate(schema.get("items", {}), item, f"{where}[{i}]")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        found += [f"{where}: is missing {k}" for k in schema.get("required", []) if k not in value]
        for key, item in value.items():
            if key in props:
                found += validate(props[key], item, f"{where}.{key}")
            elif schema.get("additionalProperties") is False:
                found.append(f"{where}: has an unknown field {key}")
    return found


def check_guide(path: Path, schema: dict) -> tuple[list[str], list[str]]:
    folder = path.parent
    try:
        guide = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return [f"cannot read guide.json: {error}"], []
    errors = validate(schema, guide)
    if errors:
        return errors, []
    warnings = []
    if guide["id"] != folder.name:
        errors.append(f"id {guide['id']!r} does not match the folder {folder.name!r}")
    if guide["status"] == "approved" and not (guide["approvedBy"] and guide["approvedOn"]):
        errors.append("an approved guide needs approvedBy and approvedOn")
    if guide["status"] != "draft" and not (guide["testedWith"] and guide["testedOn"]):
        errors.append(f"a {guide['status']} guide needs testedWith and testedOn")
    for key in ("testedOn", "approvedOn", "reviewBy"):
        if guide[key]:
            try:
                datetime.date.fromisoformat(guide[key])
            except ValueError:
                errors.append(f"{key} {guide[key]!r} is not a real date")
    step_ids = [step["id"] for step in guide["steps"]]
    errors += [f"step id {i!r} is used twice" for i in sorted(set(step_ids)) if step_ids.count(i) > 1]

    named = set()
    for step in guide["steps"]:
        for name in [step["body"], *(p["file"] for p in step.get("prompts", []))]:
            named.add(name)
            file = folder / name
            if not file.is_file():
                errors.append(f"{name} does not exist")
                continue
            body = file.read_text(encoding="utf-8")
            if not body.strip():
                errors.append(f"{name} is empty")
            if name.startswith("prompts/"):
                if body.startswith("#") or "```" in body:
                    errors.append(f"{name} must hold only the prompt, with no title or code fence")
                if len(body) > PROMPT_LIMIT:
                    errors.append(f"{name} is {len(body)} characters; the limit is {PROMPT_LIMIT}")
    # A step body can pull in a file of its skill, so that text is kept once: <!-- include: name.md -->
    for body in sorted((folder / "steps").glob("*.md")):
        for name in INCLUDE.findall(body.read_text(encoding="utf-8")):
            if ".." in name or not (folder.parents[1] / name).is_file():
                errors.append(f"steps/{body.name} includes {name}, which is not a file of this skill")
    used = {p.relative_to(folder).as_posix() for sub in ("steps", "prompts") for p in (folder / sub).glob("*.md")}
    errors += [f"{name} is not used by any step" for name in sorted(used - named)]

    if not errors and datetime.date.fromisoformat(guide["reviewBy"]) < datetime.date.today():
        warnings.append(f"review was due {guide['reviewBy']}")
    return errors, warnings


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    folders = sorted(p for p in root.glob("*/guides/*") if p.is_dir())
    if not folders:
        print("ERROR: no guides found.")
        return 1
    failed = 0
    seen: dict[str, Path] = {}
    for folder in folders:
        label = folder.relative_to(root).as_posix()
        errors, warnings = check_guide(folder / "guide.json", schema)
        if folder.name in seen:
            errors.append(f"the id is also used by {seen[folder.name].relative_to(root).as_posix()}")
        seen[folder.name] = folder
        for message in errors:
            print(f"ERROR {label}: {message}")
        for message in warnings:
            print(f"WARNING {label}: {message}")
        failed += bool(errors)
    print(f"{len(folders)} guides checked, {failed} with errors")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
