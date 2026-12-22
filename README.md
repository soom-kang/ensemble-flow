![Ensemble Flow — trumpet, upright bass and drums](assets/cover.png)

# <img src="assets/mark.svg" width="30" alt=""> Ensemble Flow

**[English](README.md) · [한국어](docs/README.ko.md)** · [v1.1.3](https://github.com/soom-kang/ensemble-flow/releases/tag/v1.1.3) · [MIT](LICENSE)

Ensemble Flow edits a fixed-camera jazz rehearsal into one chronological film with the original sound and a chapter list. A bass solo can stay wide when the drummer answers. The two directors decide independently which moment matters, then the editor chooses the shot.

**[Using Ensemble Me](docs/ensemble-me.md)** · Ensemble Flow coordinates the sessions and reviews. Ensemble Me provides the footage, style guides and rendering tools.

**On this page** · [First edit](#first-edit) · [System architecture](#system-architecture) · [Guides](#guides) · [Orca instructions](#instructions-used-by-orca)

## First edit

Open your **video project** in local Orca. In the original Codex session, select `gpt-6.3-astra` with `xhigh`. If this is your first time, [prepare the project](docs/setup.md) before sending a request.

```text
$ensemble-flow
Trumpet SOOM · Bass GUEST · Drums JIN
Keep the drummer in frame when the bass solo gets a reply.
```

Look in `output/ensemble-flow/<run-id>/` for `master.mp4` and `chapters.txt`. A serious unresolved issue leaves a candidate instead. Review the result yourself before publishing.

## System architecture

C leads the Run in one session. A analyzes the footage, then B and C write separate proposals. C combines them and renders the cut. D and E review it in fresh sessions. H joins only when you ask for bulk indexing.

![C reads the global skill and project bindings, dispatches A, B, D and E, renders locally and delivers after up to three cuts. H joins only on request.](docs/figures/overview.svg)

[HTML](docs/figures/overview.html) · [SVG](docs/figures/overview.svg) · [PNG](docs/figures/overview.png) · [Session map](docs/workflow.md#session-map)

B and D both use `claude-opus-5-6`. Their jobs and effort differ.

| Session | Effort | Job |
|---|---|---|
| B | `xhigh` | Proposes the story, then flags omissions once before rendering |
| D | `high` | Reviews the locked cut in a fresh session without the proposals |

These assignments apply to new Runs. Resume an existing Run under its original Run contract.

## Guides

| English | 한국어 | SVG | HTML |
|---|---|---|---|
| [System architecture](#system-architecture) | [시스템 아키텍처](docs/README.ko.md#시스템-아키텍처) | [EN](docs/figures/overview.svg) · [KO](docs/figures/overview.ko.svg) | [EN](docs/figures/overview.html) · [KO](docs/figures/overview.ko.html) |
| [Start in the video project](docs/setup.md) | [영상 프로젝트에서 시작하기](docs/setup.ko.md) | [EN](docs/figures/setup.svg) · [KO](docs/figures/setup.ko.svg) | [EN](docs/figures/setup.html) · [KO](docs/figures/setup.ko.html) |
| [Where the two repositories meet](docs/ensemble-me.md) | [두 저장소가 만나는 지점](docs/ensemble-me.ko.md) | [EN](docs/figures/ensemble-me.svg) · [KO](docs/figures/ensemble-me.ko.svg) | [EN](docs/figures/ensemble-me.html) · [KO](docs/figures/ensemble-me.ko.html) |
| [Follow one musical cue](docs/workflow.md) | [한 구간의 편집 과정](docs/workflow.ko.md) | [EN](docs/figures/workflow.svg) · [KO](docs/figures/workflow.ko.svg) | [EN](docs/figures/workflow.html) · [KO](docs/figures/workflow.ko.html) |
| [Who checks the revision?](docs/review.md) | [수정본은 누가 검토할까요?](docs/review.ko.md) | [EN](docs/figures/review.svg) · [KO](docs/figures/review.ko.svg) | [EN](docs/figures/review.html) · [KO](docs/figures/review.ko.html) |
| [Before sending anything again](docs/recovery.md) | [다시 요청하기 전에](docs/recovery.ko.md) | [EN](docs/figures/recovery.svg) · [KO](docs/figures/recovery.ko.svg) | [EN](docs/figures/recovery.html) · [KO](docs/figures/recovery.ko.html) |

Resume in the original session with `$ensemble-flow Resume Run <run-id>`. Finish active Runs before updating the shared skill.

Ensemble Flow follows Ensemble Me’s major version. Minor and patch releases can ship independently. Compatibility depends on the installed capabilities.

## Instructions used by Orca

[SKILL.md](SKILL.md) · [Installer](scripts/install.sh) · [Dispatcher](scripts/dispatch.sh) · [Ensemble Me](https://github.com/soom-kang/ensemble-me)

- [C · Brief](references/brief.md) — Set the lineup and references
- [H · Ingest](references/ingest.md) — Index long shoots
- [A · Analysis](references/analysis.md) — Map takes and cue times
- [B · Opus](references/opus.md) — Plan the story
- [C · Astra](references/astra.md) — Choose framing and movement
- [C · Edit](references/edit.md) — Combine proposals and lock the cut
- [D · Creative](references/creative.md) — Review attention and pacing
- [E · Editorial](references/editorial.md) — Check hands, timing and chapters
- [C · Finish](references/finish.md) — Revise and deliver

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
