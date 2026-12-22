# Before sending anything again

> **This guide describes v1.1.3.** Version 2.0 has new roles and a new flow. See [SKILL.md](../SKILL.md). The guides and diagrams will be updated separately.

[English](recovery.md) · [한국어](recovery.ko.md) · [Ensemble Flow](../README.md)

A receipt records an attempt. Only a successful `worker_done` for the matching Task lets C use the result.

![C checks the evidence before deciding whether any action is safe.](figures/recovery.svg)

[Open diagram](figures/recovery.html) · [SVG](figures/recovery.svg)

## Resume before deciding

Ask the original C session to resume by Run ID. If several Runs match, identify the right one first. Keep the starting contract, workspace, approved brief and latest locked cut. Never pick by modification time. If the contract cannot be recovered, stop and identify the required backup.

The commands below are for C in the video project. Use the session’s resolved Orca executable. Substitute the real Run ID. Inspect records only when the outcome is unclear. Follow receipt instructions and never poll.

```sh
S="$HOME/.agents/skills/ensemble-flow"
run_id='run_example'
R="$PWD/work/ensemble-flow/$run_id"
orca orchestration task-list --environment local --run "$run_id" --json
orca orchestration worker-list --environment local --run "$run_id" --json
```

Match the Run, role, Task, Dispatch, model, effort and original packet. Include replacements and recovery attempts. A pending Task stays pending. If successful, use its result only after matching `worker_done`. For a new question use a unique follow key and the latest successful Dispatch ID.

## Choose one action

Run only the command that matches the evidence.

A failed Task needs Orca permission, its cause resolved, an unchanged valid packet and the latest failed Dispatch ID. Retry once. Never restart a successful sibling. Missing receipts, empty listings or a nonzero exit alone do not justify recovery.

For an unissued request, C needs direct proof of a local failure before the CLI call or explicit Orca confirmation of absence with the request ID. Record it in `recovery.md` under the original dispatch directory. Use the [required fields](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/SKILL.md#recover-one-unissued-request). For a follow-up keep the original key, target and packet intact.

```sh
# Confirmed Task failure. Set both IDs from Orca first.
bash "$S/scripts/dispatch.sh" "$R" retry "$task_id" "$failed_dispatch_id"
```

```sh
# E never started
bash "$S/scripts/dispatch.sh" "$R" recover-start editorial
```

```sh
# B follow-up never sent
bash "$S/scripts/dispatch.sh" "$R" recover-follow opus-omissions
```

The last two examples are alternatives for different failures. Each reserves `recovery-01/` once. Exit 2 can indicate a local contract rejection. The CLI status propagates. Zero confirms submission only. Stop on uncertainty or failed recovery. Skipping B or a reviewer requires explicit permission. Missing essential analysis stops production.
