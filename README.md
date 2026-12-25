![Ensemble Flow — trumpet, upright bass and drums](assets/cover.png)

# <img src="assets/mark.svg" width="30" alt=""> Ensemble Flow

**English** · [한국어](docs/README.ko.md) · [MIT](LICENSE)

Ensemble Flow turns a fixed-camera jazz rehearsal into a film with a chapter list. Keep the original sound or choose a mix made from the recording. **One director makes the whole film.** You watch 720p previews and say what you think, and your approval starts the 1080p master.

**First time here? Follow [setup and your first request](docs/setup.md).** Ensemble Flow assigns work in local Orca. A separate video project such as [Ensemble Me](https://github.com/soom-kang/ensemble-me) holds your recordings, creative direction and production tools.

## Quick start

For the **2.2.0 candidate**, see [mixing and mastering](docs/ensemble-me.md#mixing-and-mastering). If you already have the matching installation, skip to step 3. For a candidate installation use the [approved checkout procedure](references/brief.md#pin-the-production-copy-before-creating-a-run). The command below installs the public version.

1. Have Git and Node.js with npm and npx ready. If you already have the skill, finish active Runs and back up your copy first.
2. In a terminal, install the skill for Codex across your account. This public repository needs no GitHub login.

```sh
npx skills add soom-kang/ensemble-flow -g -a codex
```

3. Prepare the [video project and its dependencies](docs/ensemble-me.md) separately. For a new film, the skill and the project must both [support Ensemble format 2](docs/ensemble-me.md#matching-the-two-copies). New Runs also require [Ensemble audio 1](references/audio.md). For an approved candidate trial, follow the [installation and identity checks](references/brief.md#pin-the-production-copy-before-creating-a-run) first. Put recordings in `input/` in shooting order.
4. Open the **video project** in local Orca. Start a fresh Codex session with `gpt-6.3-astra` at `xhigh`. Substitute your players and what each one played or sang in this request.

```text
$ensemble-flow
PLAYER_A sang and played guitar. PLAYER_B played guitar. GUEST played alto sax.
Keep both guitarists in frame when they answer each other.
```

Write it in your own words. One person can have several instruments, and several people can play the same one.

Choose the first song’s picture and sound separately. X and Y are matched excerpts, independent of the video numbers. For original-only work, just confirm the original. Approving picture and sound together on the full 720p film starts the 1080p render and preserves the approved AAC. You decide when the master is finished. Look in `output/ensemble-flow/<run-id>/` for `master.mp4` and `chapters.txt`. Revised masters use a new `rNN/` subfolder. Nothing is published.

## Who does what

| Role | Model | Job |
|---|---|---|
| Coordinator | `gpt-6.3-astra` `xhigh` | Prepares the material, shows you previews and delivers. Makes no creative decisions |
| Ingest | `gemini-helium` `medium` | Indexes a large shoot only on request |
| Ears | `gemini-4-neon` `high` | Maps every song and prepares and listens to requested mixes |
| Director | `claude-opus-5-6` or `gpt-6.3-astra` `xhigh` | Concept, camera, graphics, code, renders and revisions |
| Audience | The other model, `high` | Watches the first whole-film preview once |

![Listening produces a music map. You approve one 720p song or choose between two cuts. The audience reviews the full film once. You approve the 720p film and decide whether the 1080p master is finished.](docs/figures/overview.svg)

[HTML](docs/figures/overview.html) · [SVG](docs/figures/overview.svg) · [PNG](docs/figures/overview.png)

Your original Codex session coordinates the production. Each worker session handles only its assigned task.

If you already have a director, approve the first song or give feedback. Otherwise two directors make the same song **one after the other**, with up to one hour each including rendering. Choose a numbered cut to select its director for the remaining songs. If neither works, production pauses to discuss why.

In Ensemble Me, rendering a song at 720p takes about 1–2 minutes. Planning and editing take additional time.

To resume, use the original session with `$ensemble-flow Resume Run <run-id>`. Finish active Runs before updating. Runs made with version 1 are finished and are not resumed here.

## Guides

| Guide | Reader | Covers | Diagram |
|---|---|---|---|
| 01 [How Ensemble Flow works](docs/architecture.md) | New readers | Who decides, what Orca tracks and what code checks | [SVG](docs/figures/architecture.svg) · [HTML](docs/figures/architecture.html) |
| 02 [Start in the video project](docs/setup.md) | Anyone installing or updating | Installation, first request, updates and backups | [SVG](docs/figures/setup.svg) · [HTML](docs/figures/setup.html) |
| 03 [AI roles and model settings](docs/models.md) | Model operators | Model, agent and effort for each assignment | [SVG](docs/figures/models.svg) · [HTML](docs/figures/models.html) |
| 04 [Follow one musical moment](docs/workflow.md) | Editors | A drum reply, two trial cuts and the chosen director | [SVG](docs/figures/workflow.svg) · [HTML](docs/figures/workflow.html) |
| 05 [Where the two repositories meet](docs/ensemble-me.md) | Project maintainers | Project files, music maps and rendering tools | [SVG](docs/figures/ensemble-me.svg) · [HTML](docs/figures/ensemble-me.html) |
| 06 [Orca assignments and follow-ups](docs/dispatch.md) | Coordinators | Packets, receipts and continuing a session | [SVG](docs/figures/dispatch.svg) · [HTML](docs/figures/dispatch.html) |
| 07 [From preview to approval](docs/review.md) | Reviewers | Audience feedback, your approval and the master | [SVG](docs/figures/review.svg) · [HTML](docs/figures/review.html) |
| 08 [Before sending anything again](docs/recovery.md) | Anyone resuming a Run | Resume, distinguish failure from absence and recover once | [SVG](docs/figures/recovery.svg) · [HTML](docs/figures/recovery.html) |

## Files

- [SKILL.md](SKILL.md): roles, flow and recovery
- [references/](references): [brief](references/brief.md), [audio](references/audio.md), [ears](references/ears.md), [director](references/director.md), [trial](references/trial.md), [audience](references/audience.md), [previews and delivery](references/deliver.md), [ingest](references/ingest.md)
- [scripts/dispatch.sh](scripts/dispatch.sh) starts the roles. [scripts/handoff.py](scripts/handoff.py) handles the first-song publication and director handoff. [scripts/install.sh](scripts/install.sh) installs this copy in `~/.agents/skills/ensemble-flow` and backs up the previous one

The guides for v1.1.3 are in the [v1.1.3 tag](https://github.com/soom-kang/ensemble-flow/tree/v1.1.3/docs).

<details>
<summary>Design and review archive · historical records</summary>

- [2026-12-21-ensemble-flow-v0.2.2-review.md](docs/superpowers/plans/2026-12-21-ensemble-flow-v0.2.2-review.md)
- [2026-12-21-ensemble-flow-v0.2.2.md](docs/superpowers/plans/2026-12-21-ensemble-flow-v0.2.2.md)
- [2026-12-20-ensemble-flow-cold-review.md](docs/superpowers/specs/2026-12-20-ensemble-flow-cold-review.md)
- [2026-12-20-ensemble-flow-design.md](docs/superpowers/specs/2026-12-20-ensemble-flow-design.md)
- [2026-12-20-ensemble-flow-review.md](docs/superpowers/specs/2026-12-20-ensemble-flow-review.md)
- [2026-12-21-ensemble-flow-v0.2.2-design.md](docs/superpowers/specs/2026-12-21-ensemble-flow-v0.2.2-design.md)
- [ensemble-flow-claude-review.txt](docs/superpowers/specs/ensemble-flow-claude-review.txt)

</details>
