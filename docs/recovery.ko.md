# 다시 요청하기 전에

[English](recovery.md) · **한국어** · [Ensemble Flow](README.ko.md)

요청했다는 기록만으로는 작업이 끝났는지 알 수 없습니다. 진행은 해당 Task의 성공 보고(`worker_done`)를 받은 결과만 씁니다.

![자동 재시도는 하지 않습니다. 결과가 불분명하면 멈추고 Orca 기록을 대조합니다.](figures/recovery.ko.svg)

[도식 열기](figures/recovery.ko.html) · [SVG](figures/recovery.ko.svg)

## 이어서 작업하기

처음 제작을 요청한 세션에서 Run ID를 알려 주세요.

```text
$ensemble-flow Resume Run <run-id>
```

진행은 `run.json`, `brief.md`, 요청 기록, `approval.json`과 가장 최근의 미리보기를 읽고, 아직 끝나지 않은 작업부터 확인합니다. 해당하는 Run이 여럿이면 어느 것인지 여쭤봅니다. 1.x로 만든 Run은 이어서 만들지 않습니다. 이전 Run은 시작한 스킬과 프로젝트를 유지합니다. 음향 Run은 [고정한 버전과 단계별 표식](../SKILL.md#resume)을 대조합니다. 증거가 없거나 감독 승계가 덜 끝났으면 멈춥니다.

## 상태 확인하기

아래부터는 진행이 영상 프로젝트에서 사용하는 명령입니다. `orca`는 세션에 지정된 실행 파일로, `run_example`은 실제 Run ID로 바꿉니다. 결과가 불분명할 때만 조회하고, 기다리는 동안에는 반복해서 조회하지 않습니다.

```sh
S="$HOME/.agents/skills/ensemble-flow"
run_id='run_example'
R="$PWD/work/ensemble-flow/$run_id"
orca orchestration task-list --environment local --run "$run_id" --json
orca orchestration worker-list --environment local --run "$run_id" --json
```

응답이 없거나, 요청 기록이 없거나, 명령이 오류로 끝났다는 이유만으로 작업이 멈췄다고 판단하지 않습니다. 진행 중인 작업은 기다립니다.

## 확인된 상황에 맞는 명령 하나만 쓰기

**Orca에서 Task 실패를 확인했다면** 다음 순서로 진행합니다.

1. 실패한 시도의 `receipt.json`에 ID가 있으면 `result.taskId`를 `task_id`에, `result.dispatchId`를 `failed_dispatch_id`에 넣습니다.
2. 이 Run의 `task-list`와 `worker-list`에서 두 ID를 대조합니다. 해당 Task에서 가장 최근에 실패한 Dispatch인지, 이후에 시작해 진행 중이거나 성공한 시도가 없는지 확인합니다. 스크립트는 일치하는 요청 기록과 처음 지시문을 요구합니다. 둘 중 하나라도 없다면 실제 기록을 복구한 뒤 다시 요청합니다. 기록이 어긋나거나 결과가 불분명하면 멈춥니다.
3. 원인을 해결한 뒤 한 번만 다시 요청합니다.

```sh
bash "$S/scripts/dispatch.sh" "$R" retry "$task_id" "$failed_dispatch_id"
```

**요청이 아예 전달되지 않았다면** 원래 요청 폴더에 근거를 적은 `recovery.md`를 먼저 남깁니다. 폴더는 `dispatch/ears/`나 `dispatch/follow/<key>/`처럼 역할과 요청마다 하나씩 있습니다.

```text
Run: run_example
Role: ears
Reason: Orca를 호출하기 전에 로컬 명령이 멈췄다
Evidence: local-before-call
```

`Evidence`에는 두 값 중 하나를 씁니다.

- `local-before-call`: Orca를 호출하기 전에 이 Mac에서 실패했습니다.
- `orca-confirmed-absent`: Orca가 요청이 없다고 확인했습니다. 원래 호출의 Orca 응답이나 오류 출력(`receipt.json`, `stderr.log`)에서 해당 요청 ID를 확인해 `Request`에 적습니다. Task ID나 Dispatch ID로 대신할 수 없습니다. 요청 ID나 미발행 사실을 확인할 수 없으면 중단하세요.

후속 요청이라면 `Role`에 `follow`를 쓰고 `Key`와 `Target`을 더합니다. 처음 역할을 배정할 때 쓴 `packet.md`가 없으면 처음 지시를 확인한 뒤 `Packet: confirmed-original`을 적습니다. 후속 요청은 원래 `packet.md`와 `target.txt`가 모두 있어야만 복구할 수 있습니다. 그다음 알맞은 명령을 한 번 실행합니다.

```sh
# 역할이 시작되지 않았을 때
bash "$S/scripts/dispatch.sh" "$R" recover-start ears
```

예를 들어 `revise-S002` 요청이 Orca를 호출하기 전에 멈췄다면 `dispatch/follow/revise-S002/target.txt`에서 원래 Dispatch ID를 읽습니다. `Target`에 그 값만 적습니다. `dispatch:`는 스크립트가 전송할 때 붙입니다. `packets/revise-S002.md`와 `dispatch/follow/revise-S002/packet.md`가 바이트 단위로 일치해야 합니다. 두 파일이나 대상 기록이 누락되면 중단합니다.

아래는 해당 요청 폴더의 `recovery.md` 예시입니다. 실제 Run ID와 대상 ID를 쓰고, 전송 전에 멈췄다는 근거가 있을 때만 이 예시를 사용합니다.

```text
Run: run_example
Role: follow
Key: revise-S002
Target: dispatch_example
Reason: local command stopped before calling Orca
Evidence: local-before-call
```

```sh
# 후속 요청이 전달되지 않았을 때
key=revise-S002
bash "$S/scripts/dispatch.sh" "$R" recover-follow "$key"
```

역할 이름은 `ingest`, `ears`, `trial-first`, `trial-second`, `director`, `audience-p01`처럼 `dispatch/` 아래의 폴더 이름과 같습니다.

## 멈춰야 할 때

- 세션을 시작할 때 종료 코드 0은 CLI가 정상 종료됐다는 뜻입니다. Task 결과는 따로 기다립니다. 종료 코드 2는 로컬 검사와 Orca CLI 양쪽에서 나올 수 있습니다. 오류 출력을 읽고 `stderr.log`가 있으면 함께 살핀 뒤 Orca 기록과 대조합니다. 종료 코드나 요청 기록 누락만으로 재시도하지 않습니다.
- 복구는 요청마다 한 번만 합니다. 복구에 실패하면 멈추고 사용자에게 알립니다.
- 맡을 수 없는 역할이 있으면 어떤 역할이고 무엇이 없는지 알립니다. 허락 없이 다른 모델로 바꾸거나 유료 API를 쓰지 않습니다.
- 음악 지도 작성 중 귀가 듣지 못하면 진행이 같은 지침으로 듣습니다. 둘 다 듣지 못하면 멈춥니다. [보정본](../references/audio.md#prepare-an-offer)은 같은 귀 담당의 작업 성공 보고와 해당 믹스의 청취 기록이 있어야 제시합니다.

전달되지 않은 요청을 복구할 때 [dispatch.sh](../scripts/dispatch.sh)는 근거를 확인하고 저장된 지시문이 있다면 현재 내용과 대조합니다. 복구를 한 번으로 제한하는 `recovery-01/` 폴더는 그대로 둡니다. 다시 시도하려고 기록을 지우면 안 됩니다.

`--print`를 쓰기 전에 [지시문 미리보기와 예외](dispatch.ko.md)를 확인하세요.

```sh
bash "$S/scripts/dispatch.sh" --print "$R" ears
```

[이전 · 미리보기부터 승인까지](review.ko.md) · [처음으로](README.ko.md)
