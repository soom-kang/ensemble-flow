![Ensemble Flow — trumpet, upright bass and drums](assets/cover.png)

# <img src="assets/mark.svg" width="30" alt=""> Ensemble Flow

**English** · [한국어](docs/README.ko.md) · [MIT](LICENSE)

Ensemble Flow turns a fixed-camera jazz rehearsal into a film with the original sound and a chapter list. **One director makes the whole film.** You watch 720p previews and say what you think, and your approval starts the 1080p master.

The project supplies the tools and the direction. [Ensemble Me](https://github.com/soom-kang/ensemble-me) is the reference project, with a render engine that previews a song in about 1–2 minutes.

## Make a film

Open your video project in local Orca. In the original Codex session, select `gpt-6.3-astra` with `xhigh`. If this is your first time, [prepare the project](docs/setup.md) first.

```text
$ensemble-flow
Trumpet SOOM · Bass GUEST · Drums JIN
Keep the drummer in frame when the bass solo gets a reply.
```

You are asked three times: after the first song, after the whole film, and after the master. Look in `output/ensemble-flow/<run-id>/` for `master.mp4` and `chapters.txt`. Nothing is published.

## Who does what

| Role | Model | Job |
|---|---|---|
| Coordinator | `gpt-6.3-astra` `xhigh` | Prepares the material, shows you previews and delivers. Makes no creative decisions |
| Ears | `gemini-4-neon` `high` | Listens to every song and writes the music map |
| Director | `claude-opus-5-6` or `gpt-6.3-astra` `xhigh` | Concept, camera, graphics, code, renders and revisions |
| Audience | The other model, `high` | Watches the first whole-film preview once |

![The coordinator prepares the material and the ears listen to every song. The director makes the first song and the rest, the coordinator assembles the film and the audience watches once. You watch and answer after the first song, the whole film and the master.](docs/figures/overview.svg)

[HTML](docs/figures/overview.html) · [SVG](docs/figures/overview.svg) · [PNG](docs/figures/overview.png)

In a project's first film both directors make the same song and you choose one without seeing names.

To resume, use the original session with `$ensemble-flow Resume Run <run-id>`. Finish active Runs before updating. Runs made with version 1 are finished and are not resumed here.

## Guides

| Guide | Covers | Diagram |
|---|---|---|
| [Start in the video project](docs/setup.md) | Installing, preparing, updating and restoring | [SVG](docs/figures/setup.svg) · [HTML](docs/figures/setup.html) |
| [Where the two repositories meet](docs/ensemble-me.md) | What the skill and the video project each provide | [SVG](docs/figures/ensemble-me.svg) · [HTML](docs/figures/ensemble-me.html) |
| [Follow one musical moment](docs/workflow.md) | Commands and files at each step, and how to find a time | [SVG](docs/figures/workflow.svg) · [HTML](docs/figures/workflow.html) |
| [From preview to approval](docs/review.md) | The audience, comments, approval and the 1080p master | [SVG](docs/figures/review.svg) · [HTML](docs/figures/review.html) |
| [Before sending anything again](docs/recovery.md) | Resuming, retrying and recovering | [SVG](docs/figures/recovery.svg) · [HTML](docs/figures/recovery.html) |

## Files

- [SKILL.md](SKILL.md): roles, flow and recovery
- [references/](references): [brief](references/brief.md), [ears](references/ears.md), [director](references/director.md), [trial](references/trial.md), [audience](references/audience.md), [previews and delivery](references/deliver.md), [ingest](references/ingest.md)
- [scripts/dispatch.sh](scripts/dispatch.sh) starts the roles. [scripts/install.sh](scripts/install.sh) installs this copy in `~/.agents/skills/ensemble-flow` and backs up the previous one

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
