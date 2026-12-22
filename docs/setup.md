# Start in the video project

**English** · [한국어](setup.ko.md) · [Ensemble Flow](../README.md)

Install the global skill once per account. Keep recordings, direction and rendering tools in the video project.

![Run install.sh in the source checkout. Open the video project in Orca after installation.](figures/setup.svg)

[Open diagram](figures/setup.html) · [SVG](figures/setup.svg)

## What you need

- Git HTTPS access to this repository
- Local Orca with its CLI and the `orca-cli` and `orchestration` guides
- Subscription access to the [models required for your production](models.md)
- A video project with production tools. [Ensemble Me](ensemble-me.md) is one.

## Install the skill

```sh
git clone https://github.com/soom-kang/ensemble-flow.git
cd ensemble-flow
bash scripts/install.sh
```

The installer copies `SKILL.md`, `references/` and `scripts/dispatch.sh` to `~/.agents/skills/ensemble-flow/`. Then open a fresh Orca session in the **video project**. If another skill has the same name, specify the installed path.

[install.sh](../scripts/install.sh) stages those files in a private temporary directory under `~/.agents/` with `umask 077`. It moves any existing installation, including a symlink, to `~/.agents/backups/ensemble-flow.XXXXXX/ensemble-flow` before moving the staged copy into place. The suffix varies. Keep the printed path. The installer leaves the project and its dependencies to you.

Look for `Installed:` followed by the destination. `Previous installation:` only identifies a backup. The installer itself and the guides stay in the checkout. Run the installer again to apply local skill changes to the global copy.

## Ask for a film

1. Put the recordings in shooting order as `input/01.MP4`, `input/02.MP4` and so on. Put reference videos in the project's `references/`. The folder of the same name in this repository holds the instructions for each role.
2. In Codex select `gpt-6.3-astra` with `xhigh`. This session becomes the coordinator.
3. After `$ensemble-flow`, pair each instrument with its player. Names appear on screen exactly as you write them. If you supply photos, say what each is for.

Unless you ask otherwise, the film holds every full take in shooting order, without tuning, false starts and unrelated talk. Add “Index the shoot first” only for a large shoot.

## Update or restore

Finish every active Run. Then, in a clean Ensemble Flow checkout on main, run the following command.

```sh
git pull --ff-only && bash scripts/install.sh
```

Use one installer at a time. The previous copy, including local edits, goes to `~/.agents/backups/` and its location is printed. If replacement fails and the destination is empty, the installer attempts to restore the previous copy. To restore by hand, save the current installation elsewhere and move the backup you identified to the empty destination.

[Previous · Assign work in Orca](dispatch.md) · [Home](../README.md) · [Next · From preview to approval](review.md)
