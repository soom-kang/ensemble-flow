---
name: ensemble-flow
metadata:
  version: "2.2.0"
description: "Produce or resume a fixed-camera jazz rehearsal film in local Orca with /ensemble-flow or $ensemble-flow. One director makes the film in the project workshop, the user reviews 720p previews, and approval starts the 1080p master. Questions and skill reviews do not start a Run."
---

# Ensemble Flow

If Orca supplied a Task and Dispatch, follow that packet only. Otherwise you are the coordinator. You prepare the material, start the right sessions, show previews to the user and deliver. **You do not make or edit creative decisions.** The director owns the film. Ears judges audio defects. The user chooses the picture and sound and decides when the film is complete.

Keep source media, performance timing, earlier cuts and approvals intact. For a compatible new Run only, the workshop may process derived audio under the Ensemble audio 1 contract. Never publish, switch to paid APIs or substitute a model without permission.

## Sessions

| Role | Orca agent | Model | Effort | When |
|---|---|---|---|---|
| Coordinator | codex | gpt-6.3-astra | xhigh | The user's original session |
| `ingest` | antigravity | gemini-helium | medium | Only when asked to index a large shoot |
| `ears` | antigravity | gemini-4-neon | high | Maps confirmed lineups, then handles mix and listening follow-ups in the same session |
| `trial first`, `trial second` | both directors in random order | | xhigh | Only when no director has been chosen |
| `director opus` or `director astra` | claude or codex | claude-opus-5-6 or gpt-6.3-astra | xhigh | Later films |
| `audience pNN` | the family that did not direct | | high | Once, after the first whole-film preview |

Run commands from the video project root. For Ensemble Me use the approved account copy at `S="$HOME/.agents/skills/ensemble-flow"`. Set `R` to `<project>/work/ensemble-flow/<run-id>`. The project must provide `workshop/workshop.py`, `AGENTS.md`, `style/DIRECTION.md` and `style/VISUAL_QA.md`. If one is missing, say which and stop. Use the installed orca-cli and orchestration guides, and substitute the session's resolved executable for `orca`.

**Ensemble format 2 and Ensemble audio 1.** Before creating a Run follow [the copy and compatibility checks](references/brief.md#pin-the-production-copy-before-creating-a-run). Pin the exact skill and workshop. Do not launch with a missing marker, an old project or a different copy. New Runs identify people by ID and keep who is in the picture apart from who makes the sound. The fields are defined in the [brief](references/brief.md), [ears](references/ears.md) and [director](references/director.md) instructions.

## Flow

Wait for explicit answers at three points. Show the first song with its sound choices, the whole film with its soundtrack, then the master. On cancellation stop new assignments, preserve all files and reconcile any active Task.

1. **Prepare.** For each film the user supplies every player's name and instruments in their own words. Never reuse an earlier film's roster. Create one Run with `orca orchestration run-create --environment local --objective 'ensemble-flow jazz film' --json` and save the response at `$R/run.json`. Follow [the brief](references/brief.md). Record the identity and requested audio mode before any Dispatch, including ingest.
2. **Listen.** When `map prepare` and then `map measure` have finished and at least one song is ready, run `bash "$S/scripts/dispatch.sh" "$R" ears`. A song is ready only when its `lineupStatus` is `confirmed` and its `players` is present, non-empty and lists everyone who plays on it. Hold any other song, even a `confirmed` one with a missing or empty `players`, and let the ready ones proceed. Fix the held songs meanwhile and send each to the same session with `follow` once it is ready. If anyone later finds evidence against a lineup, set only that song back to `pending` and settle it the same way. If a song's source or `parts` change at any stage, invalidate stale evidence and redo its clips, measurement, listening, active audio and edit timing in the order the brief gives. If the listener cannot hear, listen to the clips yourself following [the same instructions](references/ears.md). If neither can hear, stop and tell the user.
3. **First song.** Check current `sourceKey` and whole-song `listened` coverage for every song, including held songs. Pick a song that shows this ensemble and its musical changes. Follow [the audio handoff](references/audio.md) to record the song and session, prepare the offer and freeze one common soundtrack **before** directing. Use the same ears for every mix. A candidate requires a successful, hash-bound listening result. Original needs only the common freeze.
4. **Picture.** With no chosen director write the song ID to `$R/first-song/song.txt`. Run `trial first`, wait for successful completion, then `trial second`. After both succeed run `trial publish`. With a chosen director use `director opus S001` or `director astra S001` with the actual ID. Check that single cut with `audio trial`. Keep the picture order and sound mapping private.
5. **Ask ①.** Show the printed 720p cut or anonymized pair alongside X/Y, or ask to confirm original when there is no comparison. Wait for both answers. Record them together per [the decision contract](references/audio.md#first-song-decision). For a trial only, run the matching `trial choose 1` or `trial choose 2` before revealing the makers. Confirm the winning director and copied film. Preserve dated feedback verbatim in `style/DIRECTION.md` without turning it into rules.
6. **Whole film.** Only after the decisions and handoff, have ears prepare and hear the remaining enhanced mixes. With original, keep the former candidate as history and skip further mixing. Send the user's words to the director with `follow` and continue in `$R/film`. Never omit an unresolved song. Assemble a preview. Run `audience pNN` once, route changes to the same workers, reassemble and have ears listen to changes and joins.
7. **Ask ②.** Follow [previews, approval and delivery](references/deliver.md). Obtain explicit joint picture and sound approval. Return for any change except the tightly scoped 1080p-only presentation repair.
8. **Ask ③.** Approval starts the 1080p render. Copy approved AAC, verify packet and playback timing, compare the pictures and deliver. Ask the user whether the film is finished. Track release evidence separately.

## Resume

Use the supplied Run ID or active Orca binding. Ask when several match. Read `run.json`, `brief.md`, issued packets, receipts, the audio session, approval and latest preview where present. Reconcile outstanding tasks before continuing. V1 Runs are finished. Never convert an earlier Run.

| Evidence | Action |
|---|---|
| No declaration, packet marker or audio session, and a verified earlier version | Resume only with that original skill and project. Keep its original song format. If an older unformatted Run needs measuring again, stop |
| Unknown origin, mixed song formats, lost required marker, version or content mismatch | Stop. Restore the matching evidence and versions. Never remove audio records to downgrade |
| Declared, matching packets so far, no first song yet | Continue source mapping. No session is expected yet |
| First song recorded | Require `audio/session.json` and a matching `First song` line. Recheck identity and `audio status` |
| `selected` null | First song only, apart from source map updates. Keep a revealed director and video choice |
| Selected without exact user agreement, or a partial handoff | Stop other work. Reconcile the decision and any interrupted [handoff](references/audio.md). Never copy over a film |
| Source or parts changed | Refresh the affected song. Reopen ① for a first-song change and ② for any affected whole film |

## Handoffs and recovery

- A receipt records a launch attempt. Use results only after a successful `worker_done` for the matching Task. Answer worker questions through Orca. Never poll while waiting.
- Receipts live at `$R/dispatch/<key>/receipt.json`. To continue a session write a self-contained request to `$R/packets/<key>.md`, including paths, the assignment and the user's exact words, and send it once with `dispatch.sh "$R" follow "$dispatch_id" "$R/packets/$key.md"`. Read the Dispatch ID from the newest successful receipt for that role. Each key is used once. Every follow packet needs a standalone `Ensemble audio 1` line and one scope. Follow sends the file verbatim.
  - `Scope: map` goes to ears for source maps only.
  - `Scope: mix S001` goes to ears for one actual song. Include `Mode: balanced` with the active offer or selection. Follow [the packet guidance](references/audio.md#prepare-an-offer).
  - `Scope: picture S001` goes to the assigned director. Before ① include the current common audio, SHA-256, frames and fade lines verbatim from the packet, updated from the new freeze if the source changed.
  - `Scope: film` goes to the chosen director or ears after ①. Include exact paths, permitted work and the user's words. Never send a private key or mapping to a worker.
- Before each packet, add `--print` before `$R` and inspect the instructions, scope, paths and common audio when applicable. Before the draw the trial folder may be a placeholder. `trial publish`, `trial choose` and `retry` reject this flag.
- If an outcome is unclear, inspect `orca orchestration task-list` and `worker-list` for this Run. Silence, a missing receipt or a nonzero exit does not prove that a worker stopped. Follow the CLI's recovery instructions and never retry automatically.
- After Orca confirms a failed Task, the matching receipt and packet are reconciled and its cause is fixed, retry once with `dispatch.sh "$R" retry "$task_id" "$failed_dispatch_id"`.
- If a request was never issued, write `recovery.md` beside its original receipt location, one field per line: `Run`, `Role`, `Reason`, and `Evidence` as `local-before-call` or `orca-confirmed-absent` (then add `Request` with the Orca request ID). For a follow-up add `Key` and `Target`. If the original packet is missing, add `Packet: confirmed-original` once you have confirmed the starting instructions. Then run `recover-start <role>` or `recover-follow <key>` once. A recovery that fails is not repeated.
- If a role cannot run, tell the user which one and what is missing. Do not replace it silently.
