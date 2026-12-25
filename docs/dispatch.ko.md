# Orca 작업 배정과 후속 요청

[English](dispatch.md) · **한국어** · [Ensemble Flow](README.ko.md)

진행은 사용자가 제작을 요청한 원래 Codex 세션에서 이 명령을 실행합니다. Task와 Dispatch를 받은 세션은 전달받은 지시문만 따릅니다. 새 Run을 시작하지 않습니다.

![지시문과 요청 기록, 같은 세션에 이어서 요청하는 법](figures/dispatch.ko.svg)

[도식 열기](figures/dispatch.ko.html) · [SVG](figures/dispatch.ko.svg)

## 귀에게 보낼 지시문 확인하기

첫 배정은 음악 지도를 위한 요청입니다. 보정은 같은 세션에 `follow`로 한 곡씩 맡깁니다. 패킷에 `Ensemble audio 1`, `Scope: mix S001`, `Mode: balanced`를 각각 한 줄로 적고 실제 곡 ID와 모드를 사용하세요. 원음만 쓰면 믹스 요청을 생략합니다.

**`--print`는 지시문 확인에만 씁니다.** 2.2에서는 `trial publish`, `trial choose`, `retry`에 이 옵션을 붙이면 실행 전에 거부합니다. 옛 버전에서는 실행될 수 있습니다. 지시문 미리보기는 내용만 보여 줍니다. 관객이 볼 영상의 존재 여부처럼 실제 배정 때만 확인하는 조건도 있습니다.

영상 프로젝트 루트에서 `run_example`을 기존 Run ID로 바꿔 실행합니다. [dispatch.sh](../scripts/dispatch.sh)는 현재 프로젝트의 `work/ensemble-flow/` 아래에 있는 Run 폴더의 절대 경로를 받습니다. 검사 대상 경로에 심볼릭 링크가 있으면 멈춥니다.

```sh
S="$HOME/.agents/skills/ensemble-flow"
run_id='run_example'
R="$PWD/work/ensemble-flow/$run_id"
bash "$S/scripts/dispatch.sh" --print "$R" ears
```

먼저 [사본과 요청서를 확인](../references/brief.md#pin-the-production-copy-before-creating-a-run)하세요. 프로젝트와 Run 경로, [청취 지침](../references/ears.md)을 확인합니다. 요청서와 곡 목록, 듣기용 클립을 준비했다면 한 번만 보냅니다.

```sh
bash "$S/scripts/dispatch.sh" "$R" ears
```

1. 스크립트가 `$R/dispatch/ears/packet.md`를 만들고 현재 작업 트리와 [역할별 설정](models.ko.md)을 지정해 Orca의 `worker-start`를 호출합니다.
2. 같은 폴더의 `receipt.json`에 CLI 출력이, `stderr.log`에 오류 출력이 남습니다. 시도한 폴더가 이미 있으면 같은 이름으로 다시 시작할 수 없습니다.
3. 해당 Task의 `worker_done`에 성공으로 보고될 때까지 기다립니다. 질문에는 Orca로 답합니다. 보고받은 `music/<song>.json` 경로와 실제로 들은 범위, 불확실한 구간을 확인합니다. 전곡을 들은 뒤 첫 곡을 고르고 [음향 인계](../references/audio.md#prepare-an-offer)를 마쳐야 감독이 시작할 수 있습니다. 결과가 불분명하면 [복구 절차](recovery.ko.md)를 따릅니다.

## 같은 세션에 이어서 요청하기

나머지 곡을 맡기거나 관객 보고서와 사용자 의견을 전할 때는 `follow`를 씁니다. 대상 세션에서 가장 최근에 성공한 요청 기록을 찾아 Dispatch ID를 `dispatch_id`에 넣습니다. 비교 제작을 했다면 사용자가 고른 영상이 어느 세션의 작품인지 확인합니다. 영상 번호와 작업 순서는 다를 수 있습니다.

예를 들어 사용자가 1번을 골랐고 `trial choose 1`이 `1.mp4 opus (trial second)`를 출력했다면 다음 순서로 확인합니다.

1. `first-song/key.txt`의 `1 b`는 1번 영상이 폴더 `b`에서 나왔다는 뜻입니다.
2. `first-song/order.txt`의 `second opus b`와 `director.txt`의 `opus`가 일치합니다. 이어 갈 세션은 두 번째 작업인 `trial-second`입니다.
3. 첫 시도가 성공했다면 `dispatch/trial-second/receipt.json`의 `result.dispatchId`를 씁니다. 재시도나 복구를 거쳤다면 같은 Task에서 성공한 최신 시도의 값을 씁니다. `result.taskId`를 Orca의 완료 보고와 대조하세요. 기록이 어긋나면 전송을 멈추고 [상태를 확인합니다](recovery.ko.md).

첫 곡의 영상과 소리를 모두 정하고 감독 승계를 마친 뒤의 예시입니다. `follow`는 헤더를 자동으로 붙이지 않으므로 `Ensemble audio 1`과 `Scope: picture S002`를 각각 한 줄로 적습니다. [요청 범위 지침](../SKILL.md#handoffs-and-recovery)에 맞게 대상과 단계를 확인합니다.

`$R/packets/revise-S002.md`에 경로와 할 일, 사용자의 말을 원문 그대로 적습니다. 이 파일만 전달되므로 따로 설명하지 않아도 이해할 수 있게 씁니다. 매번 새 키를 정합니다. 영문자나 숫자로 시작하고 영문자, 숫자, 밑줄과 붙임표만 씁니다.

```sh
key=revise-S002
bash "$S/scripts/dispatch.sh" --print "$R" follow "$dispatch_id" "$R/packets/$key.md"
```

지시문을 확인한 뒤 한 번 전송합니다.

```sh
bash "$S/scripts/dispatch.sh" "$R" follow "$dispatch_id" "$R/packets/$key.md"
```

스크립트가 Orca의 `send`로 `dispatch:<id>`에 요청을 보냅니다. `dispatch/follow/revise-S002/`에 지시문 사본, `target.txt`, 요청 기록과 로그가 남습니다. 복구에 필요하므로 보관합니다.

[이전 · 두 저장소가 만나는 지점](ensemble-me.ko.md) · [처음으로](README.ko.md) · [다음 · 미리보기부터 승인까지](review.ko.md)
