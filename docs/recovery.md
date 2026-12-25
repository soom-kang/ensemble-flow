# Before sending anything again

**English** · [한국어](recovery.ko.md) · [Ensemble Flow](../README.md)

A receipt records a launch attempt. The coordinator uses a result only after the matching Task reports a successful `worker_done`.

![Never retry automatically. If the evidence is unclear, stop and reconcile the Orca records.](figures/recovery.svg)

[Open diagram](figures/recovery.html) · [SVG](figures/recovery.svg)

## Resume a Run

Give the Run ID in the session where you asked for the film.

```text
$ensemble-flow Resume Run <run-id>
```

The coordinator reads `run.json`, `brief.md`, the receipts, `approval.json` and the newest preview, and settles unfinished tasks first. If several Runs could match, you are asked which one. Runs made with 1.x are not continued. Earlier Runs keep their exact skill and project. For an audio Run verify [the pinned versions and stage markers](../SKILL.md#resume). Stop on missing evidence or partial handoff.

## Check the state

From here on, the commands are for the coordinator in the video project. Use the session's resolved executable for `orca` and the real Run ID for `run_example`. Look up records only when an outcome is unclear, and never poll while waiting.

```sh
S="$HOME/.agents/skills/ensemble-flow"
run_id='run_example'
R="$PWD/work/ensemble-flow/$run_id"
orca orchestration task-list --environment local --run "$run_id" --json
orca orchestration worker-list --environment local --run "$run_id" --json
```

Silence, a missing receipt or a failed command does not prove that a worker stopped. Leave a running task alone.

## Use the one command that fits

**If Orca confirms a failed Task**, match the attempt to this Run before retrying.

1. When available, read `result.taskId` into `task_id` and `result.dispatchId` into `failed_dispatch_id` from the failed attempt's `receipt.json`.
2. Cross-check both IDs against `task-list` and `worker-list`. Confirm that the Dispatch is the latest failed attempt for that Task and no newer attempt is active or successful. The script requires a matching receipt and original packet. If either is missing, recover the authentic record before retrying. Stop if any record conflicts or the outcome remains unclear.
3. Fix the cause and retry once.

```sh
bash "$S/scripts/dispatch.sh" "$R" retry "$task_id" "$failed_dispatch_id"
```

**If a request was never issued,** first write `recovery.md` with the evidence in the original request folder. Each role and request has its own, such as `dispatch/ears/` or `dispatch/follow/<key>/`.

```text
Run: run_example
Role: ears
Reason: the local command stopped before calling Orca
Evidence: local-before-call
```

`Evidence` takes one of two values.

- `local-before-call`: it failed on this Mac before Orca was called.
- `orca-confirmed-absent`: Orca confirmed that there is no such request. Use the request ID from the original Orca response or error output (`receipt.json` or `stderr.log`) for `Request`. Never substitute a Task or Dispatch ID. Stop if the request ID or the absence of the request cannot be confirmed.

For a follow-up, use `follow` as the `Role` and add `Key` and `Target`. For an initial role only, if the original instructions in `packet.md` are missing, confirm what they were and add `Packet: confirmed-original`. A follow-up can be recovered only when both its original `packet.md` and `target.txt` exist. Then run the matching command once.

```sh
# A role never started
bash "$S/scripts/dispatch.sh" "$R" recover-start ears
```

For example, suppose `revise-S002` stopped before the call to Orca. Read the original Dispatch ID from `dispatch/follow/revise-S002/target.txt`. Copy only that value into `Target`. The script adds `dispatch:` when it sends. The original `packets/revise-S002.md` must match `dispatch/follow/revise-S002/packet.md` byte for byte. Stop if either file or the target record is missing.

This example shows `recovery.md` in that request folder. Substitute the actual Run and target IDs. Use this evidence only if you know the call never started.

```text
Run: run_example
Role: follow
Key: revise-S002
Target: dispatch_example
Reason: local command stopped before calling Orca
Evidence: local-before-call
```

```sh
# A follow-up was never sent
key=revise-S002
bash "$S/scripts/dispatch.sh" "$R" recover-follow "$key"
```

Role names match the folders in `dispatch/`: `ingest`, `ears`, `trial-first`, `trial-second`, `director` and names like `audience-p01`.

## When to stop

- For a worker launch, exit code 0 indicates that the CLI returned successfully. Wait for the Task result. Exit code 2 can come from a local check or from the Orca CLI. Inspect the error output and `stderr.log` if present, then reconcile the Orca records. Never retry based on the exit code or a missing receipt.
- Each request can be recovered once. If recovery fails, stop and tell the user.
- If a role cannot run, say which one and what is missing. Never switch models or use a paid API without permission.
- For mapping, the coordinator listens if the ears cannot. If neither can hear, production stops. A [mix offer](../references/audio.md#prepare-an-offer) requires successful completion by the same ears and a listening record for that exact mix.

For an unsent request, [dispatch.sh](../scripts/dispatch.sh) checks the evidence and compares any saved packet with the current instructions. A follow-up also needs its original `target.txt` and matching request file. Keep `recovery-01/` intact. It reserves the single recovery attempt. Never delete an attempt to bypass the check.

See [packet previews and exceptions](dispatch.md) before using `--print`.

```sh
bash "$S/scripts/dispatch.sh" --print "$R" ears
```

[Previous · From preview to approval](review.md) · [Home](../README.md)
