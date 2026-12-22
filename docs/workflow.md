# Follow one musical cue

> **This guide describes v1.1.3.** Version 2.0 has new roles and a new flow. See [SKILL.md](../SKILL.md). The guides and diagrams will be updated separately.

[English](workflow.md) · [한국어](workflow.ko.md) · [Ensemble Flow](../README.md)

A cue is a span of music or a visible reaction. Its ID lets the editor trace a reviewer’s timestamp back to the recording.

![An example traces a bass solo from the recording to its final timestamp.](figures/workflow.svg)

[Open diagram](figures/workflow.html) · [SVG](figures/workflow.svg)

## Session map

| Session | Agent | Model | Effort | Work |
|---|---|---|---|---|
| C | codex | gpt-6.3-astra | xhigh | Coordinate and edit |
| H | antigravity | gemini-helium | medium | Index on request |
| A | antigravity | gemini-4-neon | high | Analyze takes |
| B | claude | claude-opus-5-6 | xhigh | Propose a story |
| D | claude | claude-opus-5-6 | high | Review pacing |
| E | codex | gpt-6.3-astra | high | Check timing and framing |

B and D share a model but have different jobs. B proposes the story at `xhigh` and returns once before rendering to flag omissions. D opens a fresh session at `high` and reviews the locked cut without the proposals. This table covers video Runs only. The [system architecture](../README.md#system-architecture) shows how the sessions connect.

C stays in the original session. Verify project root, model, effort and subscription access before starting. If any are unclear, pause. Do not substitute models or switch to a paid API without permission.

## From a gesture to a cut

1. C records sources, credits, exceptions and reference choices in `brief.md`. H indexes only on request. A identifies separate takes and writes `analysis/index.md`, a TSV per song and `analysis/references.md`.
2. In this example a bass player glances at the drummer 42 seconds into F001. A marks the six-second exchange as S001-C003. New Runs count from the first displayed video frame. The start is inclusive and the end exclusive.
3. B proposes holding both musicians in frame. C independently chooses a crop and saves `direction/astra.md` before opening `direction/opus.md`. C records the choice in `direction/edit.tsv` and asks B once about omissions.
4. Removing 30 seconds of setup moves the exchange to 00:12–00:18. The cut’s `timeline.tsv` links both clocks. Reactions can overlap the performance without replaying its sound.

## Find the working files

A Run covers one film. C works under `work/ensemble-flow/<run-id>/` in the video project. These are handoffs that C coordinates as results arrive. You do not need to run each phase yourself.

| Dispatch phase | Result |
|---|---|
| `ingest` (optional) | H classifies performance, speech and uncertain spans in `ingest.tsv`. |
| `analysis` | A writes a file such as `analysis/S001.tsv` for each take. |
| `direction` | Only B starts. C writes independently in the original session. |
| `follow` | B sees only the brief, B’s proposal and the edit table, then records up to three omissions in `direction/objections.md`. |
| `review v01` | D and E write `review/v01/creative.md` and `review/v01/editorial.md` respectively. |

## When a reference comes back

C reuses an observation only when ID, relative path, byte size, UTC modification time and purpose all match and evidence is available. A checks missing or uncertain observations. C merges supported results into `work/ensemble-flow/_refs/references.md` without carrying credits forward. Reference weights guide ideas, never screen time.

[Next · Who checks the revision?](review.md)
