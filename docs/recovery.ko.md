# 다시 요청하기 전에

> **이 안내는 v1.1.3 기준입니다.** 2.0에서 역할과 흐름이 바뀌었습니다. 지금의 구조는 [SKILL.md](../SKILL.md)에 있습니다. 안내와 도식은 따로 갱신합니다.

[English](recovery.md) · [한국어](recovery.ko.md) · [Ensemble Flow](README.ko.md)

요청 기록만으로 작업 완료를 알 수 없습니다. C는 해당 Task의 `worker_done`이 성공했을 때만 결과를 사용합니다.

![C가 작업 기록을 대조한 뒤 다시 요청할 수 있는지 판단합니다.](figures/recovery.ko.svg)

[도식 열기](figures/recovery.ko.html) · [SVG](figures/recovery.ko.svg)

## 재개한 뒤 상태 확인하기

처음 작업한 C 세션에서 Run ID를 지정해 이어서 진행합니다. 후보가 여럿이면 먼저 어떤 작업인지 확인하세요. 시작 당시의 지침과 작업 공간, 승인한 요청서, 마지막 확정본을 유지합니다. 수정 시각만으로 고르지 않습니다. 당시 지침을 복원할 수 없다면 멈추고 필요한 백업을 알립니다.

아래 명령은 영상 프로젝트에서 C가 사용합니다. 세션에 지정된 Orca 실행 파일과 실제 Run ID를 사용하세요. 결과가 불분명할 때만 기록을 조회합니다. 대기 중에는 반복 조회하지 말고 요청 기록에 적힌 안내를 따릅니다.

```sh
S="$HOME/.agents/skills/ensemble-flow"
run_id='run_example'
R="$PWD/work/ensemble-flow/$run_id"
orca orchestration task-list --environment local --run "$run_id" --json
orca orchestration worker-list --environment local --run "$run_id" --json
```

교체·복구 기록을 포함해 Run, 역할, Task, Dispatch, 모델, 추론 강도와 원래 작업 지시가 일치하는지 확인합니다. 진행 중이면 기다립니다. 성공한 작업도 해당 Task의 `worker_done`을 확인하고 결과를 사용합니다. 새 질문은 고유한 키와 해당 역할에서 마지막으로 성공한 Dispatch ID를 사용합니다.

## 상황에 맞는 조치 한 가지 선택하기

아래 예시 중 해당하는 명령 하나만 사용하세요.

이미 생성된 Task가 실패했다면 원인을 해결하고 Orca가 허용할 때만 재시도합니다. 원래 지시가 여전히 유효해야 하며 가장 최근에 실패한 Dispatch ID를 사용해 한 번만 요청합니다. 함께 실행해 성공한 작업은 그대로 둡니다. 요청 기록이 없거나 목록이 비었거나 명령이 오류로 끝났다는 이유만으로 복구하지 않습니다.

미생성·미전송 복구에는 CLI 호출 전 로컬 실패를 입증할 근거나 Orca가 요청 ID와 함께 명시적으로 확인한 기록이 필요합니다. C가 원래 작업 배정 폴더에 [필수 항목](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/SKILL.md#recover-one-unissued-request)을 갖춘 `recovery.md`를 남깁니다. 후속 요청이라면 키와 대상, 작업 지시를 그대로 보존합니다.

```sh
# Task 실패 확인 후 Orca 기록에서 두 ID를 먼저 지정합니다.
bash "$S/scripts/dispatch.sh" "$R" retry "$task_id" "$failed_dispatch_id"
```

```sh
# E 작업 미생성
bash "$S/scripts/dispatch.sh" "$R" recover-start editorial
```

```sh
# B 후속 요청 미전송
bash "$S/scripts/dispatch.sh" "$R" recover-follow opus-omissions
```

마지막 두 예시는 서로 다른 실패에 쓰입니다. 각 요청의 `recovery-01/`은 한 번만 만들 수 있습니다. 종료 코드 2는 로컬 조건 위반일 수 있으며 CLI가 반환한 상태도 그대로 전달됩니다. 0은 요청 성공만 뜻합니다. 결과가 불분명하거나 복구에 실패하면 멈춥니다. B나 검토자를 생략하려면 명시적인 승인이 필요합니다. 필수 분석이 없으면 제작을 중단합니다.
