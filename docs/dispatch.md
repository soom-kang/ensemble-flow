# Orca assignments and follow-ups

**English** · [한국어](dispatch.ko.md) · [Ensemble Flow](../README.md)

The coordinator runs these commands in the original Codex session where you requested the film. A worker that receives a Task and Dispatch follows only that packet. It never starts another Run.

![Packets, receipts and continuing a session](figures/dispatch.svg)

[Open diagram](figures/dispatch.html) · [SVG](figures/dispatch.svg)

## Inspect a listening assignment

**Use `--print` only for packets.** In 2.2 the script rejects it for `trial publish`, `trial choose` and `retry` before any action. Older versions could execute those commands. Packet previews show the instructions only. They can omit launch checks, including whether a film exists for the audience.

From the video project root, replace `run_example` with an existing Run ID. [dispatch.sh](../scripts/dispatch.sh) expects the absolute path under this project's `work/ensemble-flow/` and rejects symlinks at the paths it checks.

```sh
S="$HOME/.agents/skills/ensemble-flow"
run_id='run_example'
R="$PWD/work/ensemble-flow/$run_id"
bash "$S/scripts/dispatch.sh" --print "$R" ears
```

The initial assignment covers mapping. Use `follow` to request one mix at a time from the same session. Put `Ensemble audio 1`, `Scope: mix S001` and `Mode: balanced` on separate lines with the actual song ID and mode. Skip mix requests for original-only work.

First [pin the installation and brief](../references/brief.md#pin-the-production-copy-before-creating-a-run). Check the project and Run paths and the [listening instructions](../references/ears.md). Once the brief, song list and listening clips are ready, send once.

```sh
bash "$S/scripts/dispatch.sh" "$R" ears
```

1. The script creates `$R/dispatch/ears/packet.md` and calls Orca's `worker-start` with the current worktree and the [role settings](models.md).
2. Look in the same folder for `receipt.json` (CLI output) and `stderr.log`. An existing attempt directory blocks another launch under that key.
3. Wait for a successful `worker_done` for the matching Task. Answer questions through Orca. Check the reported `music/<song>.json` paths, listening coverage and uncertainties for each song. After hearing all songs, choose the first and complete [the audio handoff](../references/audio.md#prepare-an-offer) before direction begins. If the outcome is unclear, use [recovery](recovery.md).

## Continue the same session

Use `follow` for the remaining songs, audience feedback or your comments. Set `dispatch_id` from the latest successful receipt for the intended session. After a trial, check which trial the user chose. The number on the video can differ from the order of work.

Suppose the user picks cut 1 and `trial choose 1` prints `1.mp4 opus (trial second)`.

1. In `first-song/key.txt`, `1 b` maps cut 1 to folder `b`.
2. In `first-song/order.txt`, `second opus b` maps that folder to the second trial. Confirm that `director.txt` contains `opus`. The session to continue is `trial-second`.
3. If the first attempt succeeded, use `result.dispatchId` from `dispatch/trial-second/receipt.json`. After a retry or recovery, use the latest successful attempt for that Task. Match `result.taskId` to the completion report in Orca. If the records disagree, stop and [check the status](recovery.md).

Follow sends no automatic header. Include standalone lines `Ensemble audio 1` and `Scope: picture S002` for this example, after both first-song decisions and director handoff. The [scope rules](../SKILL.md#handoffs-and-recovery) bind each request to the right worker and stage.

Write a self-contained `$R/packets/revise-S002.md` with the paths, assignment and user's exact words. The script sends this file as written. Use a fresh key each time, starting with a letter or digit and using only ASCII letters, digits, underscores and hyphens.

```sh
key=revise-S002
bash "$S/scripts/dispatch.sh" --print "$R" follow "$dispatch_id" "$R/packets/$key.md"
```

After checking the preview, send once.

```sh
bash "$S/scripts/dispatch.sh" "$R" follow "$dispatch_id" "$R/packets/$key.md"
```

Orca receives a `send` addressed to `dispatch:<id>`. The copy of the packet, `target.txt`, receipt and log stay under `dispatch/follow/revise-S002/`. Keep them for recovery.

[Previous · Where the two repositories meet](ensemble-me.md) · [Home](../README.md) · [Next · From preview to approval](review.md)
