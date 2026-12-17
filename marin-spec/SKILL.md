---
name: marin-spec
summary: Turn project discovery material into a build-ready Marin Spec (SPEC.md and PROJECT-BRIEF.md), or review an existing spec against the Marin Spec standard, without using the Marin Chat app.
description: Use this skill when asked to write a specification, requirements document, or project brief for a County of Marin project from interview notes, transcripts, or supporting documents; to find gaps in project material before writing requirements; or to review a spec against the Marin Spec standard before handing it to a coding agent.
---

# Marin spec

## Purpose

Run the Marin Spec workflow directly: analyze the project material, resolve gaps, write the spec and brief, and review them. This skill applies the standard. It does not own it.

> The standard is the source of truth. Do not restate it here, and do not keep a copy.

## Read first

Read the current versions each time.

- [The Marin Spec standard](https://github.com/marincountygov/marin-digital-standards/blob/main/product-design/spec-standard.md) (`marin-digital-standards`): the section list, evidence rules, question classes, ID formats, and review criteria.
- `interview-guide.md`: the questions to ask when there is no transcript yet.
- `templates/SPEC-TEMPLATE.md` and `templates/PROJECT-BRIEF-TEMPLATE.md`: the output shape.
- `guides/spec/prompts/01-analyze.md` through `05-build.md`: the instructions for each step. Follow them as written.

## Workflow

1. **Gather.** Read every file and message the user supplies. If there is no interview, offer the interview guide and ask the questions that matter. Do not invent answers.
2. **Analyze.** Follow `guides/spec/prompts/01-analyze.md`. Label every item Confirmed, Inferred, Recommended, or Open question. Do not write the spec yet.
3. **Resolve.** Follow `guides/spec/prompts/02-find-gaps.md`. Ask only blocking and important questions, in plain language. Leave implementation decisions to the builder.
4. **Spec.** Follow `guides/spec/prompts/03-create-spec.md` and write `SPEC.md` and `PROJECT-BRIEF.md` using the templates. Offer a Word copy of each (or formatted text the user can paste into Word) so the team can review the spec.
5. **Review.** Follow `guides/spec/prompts/04-review-spec.md`. List material issues first and wait for answers before rewriting. Keep existing IDs.
6. **Hand off.** For a MarinOS app, give the final `SPEC.md` to the `marin-app-builder` skill and the guidance in `guides/spec/prompts/05-build.md`.

## Rules

- Never turn an inferred or recommended item into a confirmed requirement without a person's answer.
- Never invent requirements, users, systems, or security controls the material and the Marin standards do not support.
- Do not infer that the built app uses AI because AI helped build it.
- Refer to `marin-digital-standards` for accessibility, content, and security. Do not copy those standards into the spec.
- Keep user-facing text in plain language, sentence case, and active voice.
- For a MarinOS app, list each screen's words as keys with their text (`page.upload.heading`: "Upload a file"), grouped by where they show (`page`, `tabs`, `form`, `action`, `status`, `error`, `empty`), and each form's fields (label, help line, required, limits, choices, error lines). The builder copies them into `text.json`, `tabs.json` and `form.json`; nothing is typed into pages (`marin-digital-standards/product-design/schema-first.md`). Do not list the shell's own lines (the no-JavaScript and loading lines, Share, Filters reset); list only an extra line the app needs under them.
- Do not commit, push, or publish anything unless asked.

## Boundaries

- The order of work for a new project, including review and approval before building, belongs to `marin-new-project`. When it is in use, its stages decide what happens after the spec.
- Building the app belongs to `marin-app-builder`.
- A deep security review belongs to `security-review`.
- Change the standard in `marin-digital-standards`. Change the prompts, templates, interview guide, and guide steps here. The `marin-chat` app copies approved guides from here.
- Guide rules, status, and approval are in the `marin-chat` skill. Run `python3 -m unittest discover -s marin-spec/tests` after a change, with `marin-digital-standards` checked out beside this repo.
