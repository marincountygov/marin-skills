# Marin New Project Skill

The one starting point for a new MarinOS app, from an empty repo to launch.

## Checklist

1. **Create.** Make a repo from [`marin-app-template`](https://github.com/marincountygov/marin-app-template) ("Use this template"). Clone it next to your other `marin-*` folders. Set only the name, description, icon and security settings; no features yet.
2. **Gather.** Put notes, transcripts and examples in the repo's `discovery/` folder. Git ignores them, so keep a shared copy somewhere else, such as a team drive.
3. **Spec.** Write `SPEC.md` and `PROJECT-BRIEF.md`. A draft spec in `discovery/` is a source to check, not the finished spec.
4. **Plan.** Write `plans/BUILD-PLAN.md`: Already done, Decisions for the build, Steps and Not built.
5. **Review.** Comment, update and approve. Nothing is built before this.
6. **Build.** One plan step at a time. If the spec changes, note it in the plan and get approval again.
7. **Launch.** Run the checks, replace the starter docs, turn on GitHub Pages and the "Check before merging" rule, move new shared pieces into the shared repos, list the app if wanted and delete the build plan.

`SKILL.md` has what to do at each stage.

## Use it

Open the new repo in your AI tool and say: "Follow marin-skills/marin-new-project/SKILL.md."

With Claude Code, you can set up a `/marin-new-project` command once. Run this from the folder that holds your `marin-*` repos:

```sh
mkdir -p ~/.claude/skills
ln -s "$PWD/marin-skills/marin-new-project" ~/.claude/skills/marin-new-project
```

The command also resumes a project that is partway through.
