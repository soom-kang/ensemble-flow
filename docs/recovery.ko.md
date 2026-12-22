# 다시 요청하기 전에

[English](recovery.md) · **한국어** · [Ensemble Flow](README.ko.md)

요청했다는 기록만으로는 작업이 끝났는지 알 수 없습니다. 진행은 해당 Task의 완료 보고(`worker_done`)를 받은 결과만 씁니다.

![진행이 작업 기록을 대조한 뒤 다시 요청할 수 있는지 판단합니다.](figures/recovery.ko.svg)

[도식 열기](figures/recovery.ko.html) · [SVG](figures/recovery.ko.svg)

## 이어서 작업하기

처음 제작을 요청한 세션에서 Run ID를 알려 주세요.

```text
$ensemble-flow Resume Run <run-id>
```

진행은 `run.json`, `brief.md`, 요청 기록, `approval.json`과 가장 최근의 미리보기를 읽고, 아직 끝나지 않은 작업부터 확인합니다. 해당하는 Run이 여럿이면 어느 것인지 여쭤봅니다. 1.x로 만든 Run은 이어서 만들지 않습니다.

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

**작업이 실패했다면** Orca에서 실패를 확인하고 원인을 해결한 뒤 한 번만 다시 요청합니다. 가장 최근에 실패한 Dispatch ID를 씁니다.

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
- `orca-confirmed-absent`: Orca가 요청이 없다고 확인했습니다. 이때는 `Request`에 Orca 요청 ID를 적습니다.

후속 요청이라면 `Role`에 `follow`를 쓰고 `Key`와 `Target`을 더합니다. 원래 지시문인 `packet.md`가 없으면 처음 지시를 확인한 뒤 `Packet: confirmed-original`을 적습니다. 후속 요청은 원래 지시문이 있어야만 복구할 수 있습니다. 그다음 알맞은 명령을 한 번 실행합니다.

```sh
# 역할이 시작되지 않았을 때
bash "$S/scripts/dispatch.sh" "$R" recover-start ears
```

```sh
# 후속 요청이 전달되지 않았을 때
bash "$S/scripts/dispatch.sh" "$R" recover-follow "$key"
```

역할 이름은 `ingest`, `ears`, `trial-first`, `trial-second`, `director`, `audience-p01`처럼 `dispatch/` 아래의 폴더 이름과 같습니다.

## 멈춰야 할 때

- 종료 코드 0은 요청을 보냈다는 뜻일 뿐, 작업이 끝났다는 뜻이 아닙니다. 2는 로컬 조건에 맞지 않아 보내지 않았다는 뜻일 수 있습니다. 그 밖에는 Orca의 종료 코드가 그대로 나옵니다.
- 복구는 요청마다 한 번만 합니다. 복구에 실패하면 멈추고 사용자에게 알립니다.
- 맡을 수 없는 역할이 있으면 어떤 역할이고 무엇이 없는지 알립니다. 허락 없이 다른 모델로 바꾸거나 유료 API를 쓰지 않습니다.
- 귀가 소리를 듣지 못하면 진행이 같은 지침으로 듣습니다. 둘 다 듣지 못하면 제작을 멈춥니다.

요청을 보내지 않고 지시문만 보려면 `$R` 앞에 `--print`를 넣습니다.

```sh
bash "$S/scripts/dispatch.sh" --print "$R" ears
```
