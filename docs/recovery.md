# Before sending anything again

**English** · [한국어](recovery.ko.md) · [Ensemble Flow](../README.md)

A receipt records an attempt, not a result. The coordinator uses a result only after the matching Task reports `worker_done`.

![The coordinator checks the records before deciding whether anything can be sent again.](figures/recovery.svg)

[Open diagram](figures/recovery.html) · [SVG](figures/recovery.svg)

## Resume a Run

Give the Run ID in the session where you asked for the film.

```text
$ensemble-flow Resume Run <run-id>
```

The coordinator reads `run.json`, `brief.md`, the receipts, `approval.json` and the newest preview, and settles unfinished tasks first. If several Runs could match, you are asked which one. Runs made with 1.x are not continued.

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

**If a task failed,** confirm the failure in Orca and fix its cause, then retry once. Use the latest failed Dispatch ID.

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
- `orca-confirmed-absent`: Orca confirmed that there is no such request. Add `Request` with the Orca request ID.

For a follow-up, use `follow` as the `Role` and add `Key` and `Target`. If the original instructions in `packet.md` are missing, confirm what they were and add `Packet: confirmed-original`. A follow-up can be recovered only when its original packet exists. Then run the matching command once.

```sh
# A role never started
bash "$S/scripts/dispatch.sh" "$R" recover-start ears
```

```sh
# A follow-up was never sent
bash "$S/scripts/dispatch.sh" "$R" recover-follow "$key"
```

Role names match the folders in `dispatch/`: `ingest`, `ears`, `trial-first`, `trial-second`, `director` and names like `audience-p01`.

## When to stop

- Exit code 0 means only that the request was sent, not that the work is done. Code 2 can mean that a local check refused it and nothing was sent. Otherwise you see Orca's own exit code.
- Each request can be recovered once. If recovery fails, stop and tell the user.
- If a role cannot run, say which one and what is missing. Never switch models or use a paid API without permission.
- If the ears cannot hear, the coordinator listens with the same instructions. If neither can hear, production stops.

To read the instructions without sending anything, put `--print` before `$R`.

```sh
bash "$S/scripts/dispatch.sh" --print "$R" ears
```
