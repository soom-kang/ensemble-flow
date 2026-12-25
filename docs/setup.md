# Start in the video project

**English** · [한국어](setup.ko.md) · [Ensemble Flow](../README.md)

Follow these steps before starting a production (a Run). Install the skill once for your account and prepare a separate project for the film.

![Choose one route to the same global skill. Use npx for a public install or run install.sh from a checkout for a backup. Open the video project in Orca.](figures/setup.svg)

[Open diagram](figures/setup.html) · [SVG](figures/setup.svg)

## Install the skill

**For the 2.2.0 candidate**, skip the public installation steps below. If you have the approved copy, [check it against the project](#ask-for-a-film). Use the [approved local checkout](#install-from-a-checkout) for a first install or replacement.

**1. Check the tools and any existing installation.** You need Git and Node.js with npm and npx. No GitHub login is needed to install this public skill. In a terminal, check that the repository lists `ensemble-flow` before installing it.

```sh
git --version
node --version
npm --version
npx --version
npx skills add soom-kang/ensemble-flow --list
```

If `~/.agents/skills/ensemble-flow/` already exists, finish active Runs and save a copy outside the skills directory before replacing it. Do not count on `npx` to back it up. For automatic backup, use the [checkout method](#install-from-a-checkout) instead. Both methods write to the same location. Choose one.

**2. Install for Codex.** `-g` makes the skill available across projects for this account. `-a codex` selects Codex.

```sh
npx skills add soom-kang/ensemble-flow -g -a codex
```

With `skills` 1.12.2, choose **Yes** to proceed and **No** if offered the optional `find-skills`. Look for `Installed 1 skill`. Append `-y` to accept prompts automatically only after checking the destination.

**3. Verify the installation.** Check the account listing and the files the coordinator needs.

```sh
npx skills list -g -a codex
ls ~/.agents/skills/ensemble-flow/{SKILL.md,references/brief.md,scripts/dispatch.sh,scripts/handoff.py}
```

This CLI version also copies the guides and scripts. The list may say `not linked` until the CLI detects Codex. If files are missing or a fresh Codex session cannot read the installed skill, check the account and path before starting.

## Ask for a film

For a candidate production in Ensemble Me, compare the installed skill, references and both runtime scripts with the approved checkout, then pin `S="$HOME/.agents/skills/ensemble-flow"` for the Run. Follow [the identity procedure](../references/brief.md#pin-the-production-copy-before-creating-a-run) from the video project before creating a Run.

**4. Prepare the video project.** Follow [Ensemble Me’s Mac setup](ensemble-me.md#set-up-a-mac) or prepare a compatible workshop. Check that the skill and the project [support the same format](ensemble-me.md#matching-the-two-copies). Install project dependencies before production. You also need local Orca, its CLI, the `orca-cli` and `orchestration` guides and subscription access to the [required models](models.md).

Open local Orca on your Mac. Check the CLI path and both guides in a terminal. These commands do not start a Run.

```sh
command -v orca
orca skills get orca-cli
orca skills get orchestration
```

Expect an executable path followed by the guides named `orca-cli` and `orchestration`. If there is no path, check the Orca CLI installation and your shell’s `PATH`. If `skills get` is unknown, update Orca and check again.

Put recordings in shooting order in the project (`input/01.MP4`, `input/02.MP4`, …). Put reference videos in the project’s `references/`. The skill’s `references/` holds role instructions.

**5. Open the video project root in local Orca.** Start a fresh Codex session with `gpt-6.3-astra` at `xhigh`. This original session coordinates your Run. A worker with a Task and Dispatch handles only its assignment. Return to the original session to give feedback or resume.

**6. Request the film.** Say who played and what each person played or sang, with names spelled as the credits should appear. If you supply photos, say what each is for.

```text
$ensemble-flow
PLAYER_A sang and played guitar. PLAYER_B played guitar. GUEST played alto sax.
PLAYER_B sat out the second song.
```

The second line is optional. Any clear wording works, including a short list such as `Trumpet PLAYER_A · Bass GUEST · Drums PLAYER_B`. You do not need IDs, positions or solo times. The coordinator asks only when a name or instrument is unclear, or when the recording does not show who took part in a song.

If several skills share the name, specify the full path in your request, for example `$ensemble-flow Use ~/.agents/skills/ensemble-flow/SKILL.md to edit this rehearsal. Trumpet SOOM · Bass GUEST · Drums JIN`.

Unless you ask otherwise, the film holds every full take in shooting order, without tuning, false starts and unrelated talk. Add “Index the shoot first” only for a large shoot.

[Review the first song](workflow.md#choosing-a-director) before work continues. Choose X or Y independently, or confirm the original when no comparison is offered. Approve the single cut or give feedback. If shown two anonymous cuts, pick one or explain why neither works. Each trial director has up to one hour including rendering, and the two work in sequence.

## Install from a checkout

The example below starts from a fresh public checkout. To install a local candidate, run only the last line in the approved checkout. Before replacing an installation, finish active Runs and Dispatches and confirm installation approval.

```sh
git clone https://github.com/soom-kang/ensemble-flow.git
cd ensemble-flow
bash scripts/install.sh
```

The installer copies `SKILL.md`, `references/`, `scripts/dispatch.sh` and `scripts/handoff.py` to `~/.agents/skills/ensemble-flow/`.

[install.sh](../scripts/install.sh) stages those files in a private temporary directory under `~/.agents/` with `umask 077`. It moves any existing installation, including a symlink, to `~/.agents/backups/ensemble-flow.XXXXXX/ensemble-flow` before moving the staged copy into place. The suffix varies. Keep the printed path. The installer leaves the project and its dependencies to you.

Look for `Installed:` followed by the destination. `Previous installation:` only identifies a backup. The installer itself and the guides stay in the checkout. Run the installer again to apply local skill changes to the global copy. Continue with step 4 after installation.

## Update or restore

Update manually after all Runs finish. For an `npx` install, back up the current copy yourself, repeat step 2 and verify with step 3. For the checkout method, run this in a clean Ensemble Flow checkout on `main`.

```sh
git pull --ff-only && bash scripts/install.sh
```

Use one installer at a time. Only the checkout script moves the previous copy, including local edits, to `~/.agents/backups/` and prints its location. If replacement fails and the destination is empty, the installer attempts to restore the previous copy. To restore by hand, save the current installation elsewhere and move the backup you identified to the empty destination.

[Previous · How Ensemble Flow works](architecture.md) · [Home](../README.md) · [Next · AI roles and model settings](models.md)
