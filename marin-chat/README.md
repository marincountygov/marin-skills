# Marin Chat

Guides that help County of Marin staff use a chat tool to apply Marin's digital standards to their own work. Each guide is a set of steps with copy-and-paste prompts, tested in Microsoft 365 Copilot.

The standards these prompts apply are canonical in [marin-digital-standards](https://github.com/marincountygov/marin-digital-standards).

## Files

- `SKILL.md`: how guides are built, tested, and approved.
- `guides/<id>/`: one guide, with `guide.json`, `steps/`, and `prompts/`.
- `schema/guide.schema.json`: the fields in `guide.json`.
- `scripts/check_guides.py`: checks every guide in the repo.
- `tests/test-log.md`: every Copilot test run, what failed, and what changed.
- `tests/inputs/`: made-up test material.

## Check

```bash
python3 marin-chat/scripts/check_guides.py
python3 -m unittest discover -s marin-chat/tests
```
