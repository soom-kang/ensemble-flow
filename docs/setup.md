# Start in the video project

> **This guide describes v1.1.3.** Version 2.0 has new roles and a new flow. See [SKILL.md](../SKILL.md). The guides and diagrams will be updated separately.

[English](setup.md) · [한국어](setup.ko.md) · [Ensemble Flow](../README.md)

Install the global skill once per account. Keep recordings, dependencies and each edit in the video project.

![Install once, then start a new Orca session in the project.](figures/setup.svg)

[Open diagram](figures/setup.html) · [SVG](figures/setup.svg)

## Choose one installation route

You need Git HTTPS access to the repositories you use, local Orca with its CLI, the `orca-cli` and `orchestration` guides, and subscription access to the assigned models. Prepare FFmpeg, FFprobe and your project’s renderer before starting. On a Mac with Remotion, install [Google Chrome](https://www.google.com/chrome/) first.

**Using Ensemble Me?** From its root, run `bash scripts/install-ensemble-flow.sh`. This selects the official Ensemble Flow `main` once. [Project setup and updates](ensemble-me.md) cover the rest.

**Using another video project?** Install the checkout you intend to use.

```sh
git clone https://github.com/soom-kang/ensemble-flow.git
cd ensemble-flow
bash scripts/install.sh
```

The installer copies `SKILL.md`, `references/` and the dispatcher to `~/.agents/skills/ensemble-flow/`. Open a fresh Orca session in the **video project**. If another skill has the same name, specify the installed path.

## Prepare a take

1. Put the recordings in shooting order as `input/01.MP4`, `input/02.MP4` and so on. Put permitted reference footage in the project’s `references/`. The folder of the same name here contains instructions.
2. Choose the [coordinator and model](workflow.md). Provide this session’s instrument and credit pairs. Identify any photos and what they may illustrate.
3. Request a chronological edit. Add “Index the shoot before analysis” only for a large shoot where you want that extra pass.

## Update or restore

Finish active Runs. In a clean Ensemble Flow checkout on main, run `git pull --ff-only && bash scripts/install.sh`. Use one installer at a time. The previous copy, including local edits, goes under `~/.agents/backups/`. On replacement failure the installer attempts to restore it if the destination is empty. If recovery is needed, preserve any current installation separately and restore only the identified backup to an empty destination. Never switch the skill mid-Run.

[Next · Where the two repositories meet](ensemble-me.md)
