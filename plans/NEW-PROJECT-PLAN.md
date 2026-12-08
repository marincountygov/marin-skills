# New project plan

A single starting point for standing up a new Marin project: create the repo, add the documents, write the spec and plan, review, then build.

## What exists today

- `marin-app-template` is a public GitHub template for new apps.
- `marin-digital-standards` holds the spec standard, and `marin-skills` holds its prompts and templates.
- The `marin-spec` skill turns project material into `SPEC.md` and `PROJECT-BRIEF.md`.
- The `marin-app-builder` skill builds an app from a finished spec.

Missing: one place that puts these in order, a standard folder for source documents, a build plan step and a clear approval before building.

## Where it goes

- `marin-skills/marin-new-project/SKILL.md`: the steps an assistant follows.
- `marin-skills/marin-new-project/README.md`: the same steps as a short checklist for people.

It only sets the order. It links to the spec standard, template and builder skill and does not copy them.

## How to use it later

1. Create the repo from the template.
2. Clone it next to the other `marin-*` folders and put the documents in the `discovery/` folder that is already there.
3. Open the new folder and type `/marin-new-project`.

The command works on this computer after a one-time link:

```sh
ln -s ~/Git/marin/marin-skills/marin-new-project ~/.claude/skills/marin-new-project
```

Anyone without the link can say: "Follow marin-skills/marin-new-project/SKILL.md."

## The stages

| Stage | What happens | Output | Moves on when |
| --- | --- | --- | --- |
| 1. Create | Make the repo from `marin-app-template`; clone it | Repo with starter files | The starter page runs locally |
| 2. Gather | Add notes, transcripts and examples to `discovery/` | Source documents | The owner says the material is in |
| 3. Spec | Run the `marin-spec` skill: analyze, fill gaps, write | `SPEC.md`, `PROJECT-BRIEF.md` | Blocking questions are answered |
| 4. Plan | Turn the spec into build steps, one per session | `plans/BUILD-PLAN.md` | The plan is written |
| 5. Review | The owner and others comment; update spec and plan | Updated files, status "Approved" with date | The owner approves |
| 6. Build | Run `marin-app-builder`, one plan step at a time | Working app | Acceptance criteria pass |
| 7. Launch | Checks, catalog entry, delete the build plan | Live app | The owner signs off |

Rules:

- Nothing gets built before stage 5 is approved.
- Each stage ends with a stop and a short report.
- The status line at the top of `plans/BUILD-PLAN.md` records the stage, so a later session can resume.

## Source documents stay private

New repos from this template are likely public, so raw notes and transcripts are never committed. Keep a shared copy elsewhere, such as a team drive.

The template ships with the `discovery/` folder, so every new repo has it and no one creates it by hand. It holds one committed file, `discovery/README.md`, which says what to put there and that nothing else in the folder is committed. The template's `.gitignore` does this:

```gitignore
discovery/*
!discovery/README.md
```

`SPEC.md` and `PROJECT-BRIEF.md` get a check for names and sensitive details before the first commit.

## Build order

1. `marin-skills`: add `marin-new-project/` (skill and checklist), and add it to the main README.
2. `marin-app-template`: add `discovery/README.md` and the `.gitignore` lines above, point the README to the new skill, and fix the old shell version numbers in the README (it says 2.0.0 and 1.12.2; the template is on 2.23.1).
3. `marin-skills`: point `marin-app-builder` and `marin-spec` to the new skill.
4. On this computer: create the link in `~/.claude/skills/`.
5. Test with the next real project and fix what was unclear.

## Not included

- Scripts that create the repo automatically.
- Changes to the spec standard.
- Changes to existing apps.

## Decisions

- This is for MarinOS apps only.
- Source documents in `discovery/` stay out of git.
- The `discovery/` folder comes with the template.
