---
name: marin-new-project
summary: Take a new MarinOS project from an empty repo to a live app in seven stages, with an approval before anything is built.
description: Use this skill when asked to start, stand up, or kick off a new MarinOS project or app, or to resume one that has not launched yet. It sets the order of the work (create, gather, spec, plan, review, build, launch) and hands each stage to the skill or repo that owns it.
---

# Marin new project

## Purpose

Start every new MarinOS app the same way. This skill sets the order. It does not own the spec standard, the template or the build rules, and does not copy them.

For MarinOS apps only.

## Find the stage first

Work in the new app's repository. If `plans/BUILD-PLAN.md` exists, read its status line and resume there. Otherwise, if `SPEC.md` exists, go to stage 4. Otherwise, if the repository has files from the template, go to stage 2. Otherwise, start at stage 1.

Tell the user which stage you are on.

## Stages

Stop at the end of each stage, report briefly, and wait.

### 1. Create

- The user creates the repository from [`marin-app-template`](https://github.com/marincountygov/marin-app-template) ("Use this template") and clones it next to the other `marin-*` folders. Create or publish a repository only if the user asks.
- Run it locally as the template README says.
- Setup before approval is limited to the app's name, description, icon and security settings. Build no features, such as a sign-in or password screen, until stage 5 is approved.
- Write the app description in `marin.yml` (`project.description`): a verb first, at most 60 characters, no period, 8th-grade words (*Make a QR code for a County website*). Run `python3 vendor/marinos/audit-descriptions.py . --fix` to copy it into the page. The rules are "Descriptions" in `marin-digital-standards/content-design/interface-writing.md`.

Done when the starter page runs.

### 2. Gather

- The user puts notes, transcripts, examples and other source material in `discovery/`. The folder comes with the template.
- If `discovery/` is missing or Git does not ignore its contents, fix that before anything is added: copy `discovery/README.md` and the `discovery/` lines of `.gitignore` from the template.
- If there is no interview yet, offer the [interview guide](../marin-spec/interview-guide.md).

Done when the user says the material is in.

### 3. Spec

- Follow the [`marin-spec`](../marin-spec/SKILL.md) skill on everything in `discovery/`.
- If `discovery/` holds a draft spec or brief written somewhere else, treat it as one more source to check against the others. It is not a finished spec.
- Write `SPEC.md` and `PROJECT-BRIEF.md` at the root of the repository.
- List each screen's words as keys and its form fields in `SPEC.md` (a heading, labels, buttons, help lines, status and error lines), so the build starts from the app's `text.json`, `tabs.json` and `form.json` (`marin-digital-standards/product-design/schema-first.md`). The no-JavaScript and loading lines are the shell's; list only an extra line under them if the app's people need one.
- Pick the offline mode with the owner and write it in `SPEC.md`: `none` (always needs a connection, like chat), `shell` (pages open offline, data needs a connection) or `full` (the app and its own data work offline, like a file tool). Every app can be added to a home screen. The modes are "Home screen and offline" in the template's `docs/development.md`.

Done when the blocking questions are answered.

### 4. Plan

- Write `plans/BUILD-PLAN.md`: the build steps in order, each small enough for one session, each naming the requirement IDs it covers and how to check it.
- Plan to use no outside code. If a step needs a library, font, package or outside service that is not on `marin-digital-standards/security/approved-dependencies.json`, make the request its own step before any step that uses it. The form is in `marin-digital-standards/security/dependencies.md`.
- Make turning on `pwa:` with the spec's offline mode one of the steps, after the `APP_` placeholders and the icon in `catalog-entry.json` are filled in.
- Put this line directly under the title: `Status: Stage 5, in review`.
- Use these sections, in this order: **Already done** (setup from stage 1), **Decisions for the build** (choices that settle open questions or name a sibling app to copy), **Steps** (numbered, each with a **Covers** line for requirement and acceptance IDs and a **Check** line) and **Not built** (requirements left for later, and why).

Done when the plan is written.

### 5. Review

- The owner and others comment. Update `SPEC.md`, `PROJECT-BRIEF.md` and the plan.
- When the owner approves, set the status line to `Status: Approved (date), stage 6`.

Done when the owner approves. Do not take silence or a partial answer as approval.

### 6. Build

- Follow the [`marin-app-builder`](../marin-app-builder/SKILL.md) skill, one plan step at a time.
- Write the words from the spec into `text.json` (tabs into `tabs.json`, fields into `form.json`) before the screens: pages and scripts hold keys, never words. `audit-text.py --fail` starts strict, with no baseline.
- Mark each step done in the plan.
- If the work shows the spec is wrong, stop, update the spec and plan, and get approval again. Add a `Changes after step N` section to the plan that lists what changed. When the owner approves, set the status line to `Status: Approved again (date), stage 6`.

Done when every acceptance criterion in `SPEC.md` passes.

### 7. Launch

- Run the checks and the reviews the builder skill calls for.
- Check that `.github/workflows/pr-text.yml` and the `## Updates` pull request template came with the template, and that every pull request so far has a plain title and points: they show on the app's Updates page.
- Replace the template's text in `README.md`, `AGENTS.md`, `CHANGELOG.md` and `docs/development.md` with the app's own.
- The owner turns on GitHub Pages and adds a branch rule on `main` named "Check before merging" that requires a pull request and a passing `check`. Check that the shared link opens the app.
- Move anything new the build made that other apps can use, such as a pattern, an icon or a fix, into the shared layers (`marin-ui`, `marin-app-shell`, `marin-app-template`, `marin-digital-standards`, `marin-skills`). Name each one in the launch report.
- Register the app in the MarinOS catalog, as the builder skill describes, if the owner wants it listed. Its address is the catalog entry's `url`, the same as `deployment.url` in `marin.yml`; nothing else in the app types a MarinOS address (`audit-hosts.py` checks).
- Delete `plans/BUILD-PLAN.md`.

Done when the owner signs off.

## Rules

- Build nothing before stage 5 is approved.
- Never commit anything in `discovery/` except its `README.md`. Do not force-add it.
- The repository may be public. Before the first commit of `SPEC.md` or `PROJECT-BRIEF.md`, check them for names of people, contact details and other sensitive details, and tell the user what you find.
- Commit, push or publish only when the user asks.
