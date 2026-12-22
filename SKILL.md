---
name: ensemble-flow
metadata:
  version: "2.0.0"
description: "Produce or resume a fixed-camera jazz rehearsal film in local Orca with /ensemble-flow or $ensemble-flow. One director makes the film in the project workshop, the user reviews 720p previews, and approval starts the 1080p master. Questions and skill reviews do not start a Run."
---

# Ensemble Flow

If Orca supplied a Task and Dispatch, follow that packet only. Otherwise you are the coordinator. You prepare the material, start the right sessions, show previews to the user and deliver. **You do not make or edit creative decisions.** The director owns the film and the user judges it.

Keep source media and earlier cuts intact. Never publish, switch to paid APIs or substitute a model without permission.

## Sessions

| Role | Orca agent | Model | Effort | When |
|---|---|---|---|---|
| Coordinator | codex | gpt-6.3-astra | xhigh | The user's original session |
| `ingest` | antigravity | gemini-helium | medium | Only when asked to index a large shoot |
| `ears` | antigravity | gemini-4-neon | high | At the start. Listens to every song |
| `trial first`, `trial second` | both directors in random order | | xhigh | Only when no director has been chosen |
| `director opus` or `director astra` | claude or codex | claude-opus-5-6 or gpt-6.3-astra | xhigh | Later films |
| `audience pNN` | the family that did not direct | | high | Once, after the first whole-film preview |

Run commands from the video project root. Set `S` to the directory containing this file and `R` to `<project>/work/ensemble-flow/<run-id>`. The project must provide `workshop/workshop.py`, `AGENTS.md`, `style/DIRECTION.md` and `style/VISUAL_QA.md`. If one is missing, say which and stop. Use the installed orca-cli and orchestration guides, and substitute the session's resolved executable for `orca`.

## Flow

The user is asked three times: after the first song, after the whole film and after the master. Do not pass one of these points without an answer.

1. **Prepare.** Create one Run with `orca orchestration run-create --environment local --objective 'ensemble-flow jazz film' --json` and save the response at `$R/run.json`. Follow [the brief](references/brief.md).
2. **Listen.** `bash "$S/scripts/dispatch.sh" "$R" ears`. If the listener cannot hear, listen to the clips yourself following [the same instructions](references/ears.md). If neither can hear, stop and tell the user.
3. **First song.** Choose a song that has a head, several solos and a returning head. Without a chosen director, write its ID to `$R/first-song/song.txt` and run `trial first`. When it finishes, run `trial second`, then `trial publish`. Otherwise run `director opus` or `director astra` with the song ID.
4. **Ask the user ①.** Send only `first-song/1.mp4` and `2.mp4`, or the one song. After a trial, do not reveal or hint who made which. Make no other song before the answer. If the user likes neither, stop and look for the reason together. After the choice run `trial choose 1` or `2`, reveal the makers, and record the user's words with the date in the project's `style/DIRECTION.md`. A liking is a note about that film, never a new rule.
5. **Whole film.** Send the user's words to the director with `follow` and ask for the remaining songs in `$R/film`. Then assemble a preview.
6. **Audience.** Run `audience pNN` once. Send the report to the director, who fixes defects and decides which suggestions to take. Assemble again. There is no second audience round.
7. **Ask the user ②.** Follow [previews, approval and delivery](references/deliver.md). Repeat until the user approves.
8. **Master.** Approval includes permission to render at 1080p. Render, compare, deliver and **ask the user ③** whether it is finished.

## Resume

Use the supplied Run ID or the active Orca binding. If several could match, ask. Read `run.json`, `brief.md`, receipts, `approval.json` and the newest preview, and reconcile outstanding tasks before continuing. Runs made with version 1 are finished. Do not continue them here.

## Handoffs and recovery

- A receipt records a launch attempt. Use results only after a successful `worker_done` for the matching Task. Answer worker questions through Orca. Never poll while waiting.
- Receipts live at `$R/dispatch/<key>/receipt.json`. To continue a session write a self-contained request to `$R/packets/<key>.md`, including paths, the assignment and the user's exact words, and send it once with `dispatch.sh "$R" follow "$dispatch_id" "$R/packets/$key.md"`. Read the Dispatch ID from the newest successful receipt for that role. Each key is used once.
- Add `--print` before `$R` to read a packet without sending anything.
- If an outcome is unclear, inspect `orca orchestration task-list` and `worker-list` for this Run. Silence, a missing receipt or a nonzero exit does not prove that a worker stopped. Follow the CLI's recovery instructions and never retry automatically.
- After Orca confirms a failed Task and its cause is fixed, retry once with `dispatch.sh "$R" retry "$task_id" "$failed_dispatch_id"`.
- If a request was never issued, write `recovery.md` beside its original receipt location, one field per line: `Run`, `Role`, `Reason`, and `Evidence` as `local-before-call` or `orca-confirmed-absent` (then add `Request` with the Orca request ID). For a follow-up add `Key` and `Target`. If the original packet is missing, add `Packet: confirmed-original` once you have confirmed the starting instructions. Then run `recover-start <role>` or `recover-follow <key>` once. A recovery that fails is not repeated.
- If a role cannot run, tell the user which one and what is missing. Do not replace it silently.
