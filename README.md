# <img src="assets/mark.svg" width="32" alt=""> Ensemble Flow

![주홍색 선으로 네 연주자를 잇는 재즈 음반 스타일의 표지](assets/cover.png)

**v0.2.2** · 고정 카메라 한 대로 찍은 재즈 합주 영상을 긴 공연 영상으로 편집하는 Orca 스킬입니다. 원음과 연주 흐름을 유지하고, 완성본에 맞춰 곡별 시작 시간을 정리합니다.

## 역할별 모델과 effort

**Codex에서 `gpt-6.3-astra`와 `xhigh`를 선택하고 시작하세요.** 이 세션이 C입니다. C는 편집을 끝까지 맡고, [dispatch.sh](scripts/dispatch.sh)가 나머지 역할의 모델과 effort를 지정합니다.

| 세션 | 역할 | Orca agent | 모델 ID | Effort | 담당 작업 |
|---|---|---|---|---|---|
| **C** | 총괄 · 연출 · 구현 | codex | `gpt-6.3-astra` | **xhigh** | 화면 연출안 작성, 두 안 통합, 렌더링과 최종 수정 |
| **H** | 대량 색인 · 요청 시 | antigravity | `gemini-helium` | **medium** | 연주·대화·불확실한 구간을 먼저 분류 |
| **A** | 분석 | antigravity | `gemini-4-neon` | **high** | 곡과 솔로의 경계, 주고받는 연주, 구도와 참고 영상 분석 |
| **B** | 공동 연출 | claude | `claude-opus-5-5` | **xhigh** | 이야기와 연주자 반응 중심의 연출안 작성, 통합 후 누락 확인 |
| **D** | 독립 리뷰 · 감상 | claude | `claude-opus-5-5` | **high** | 호흡, 반복, 유머와 몰입을 깨는 지점 검토 |
| **E** | 독립 리뷰 · 편집 | codex | `gpt-6.3-astra` | **high** | 컷 타이밍, 손과 얼굴 가림, 자막과 챕터 시점 검토 |

같은 모델을 쓰더라도 **B와 D, C와 E는 각각 별도 세션**입니다. 리뷰어는 연출안과 상대방의 의견을 읽지 않고 같은 편집본을 봅니다.

## 설치와 첫 편집

저장소에 접근할 수 있는 Mac에서 다음 명령으로 전역 스킬을 설치합니다. Ensemble Me에서는 해당 프로젝트의 `bash scripts/install-ensemble-flow.sh`를 사용하면 프로젝트가 지정한 커밋을 설치합니다.

```bash
git clone https://github.com/soom-kang/ensemble-flow.git
cd ensemble-flow
bash scripts/install.sh
```

이 저장소의 main을 따라가려면 제작 종료 후 저장소 루트에서 `git pull --ff-only && bash scripts/install.sh`를 실행합니다. 기존 설치본은 `~/.agents/backups/`에 보관합니다. 설치 위치는 `~/.agents/skills/ensemble-flow/`입니다. 새 세션에서 사용하세요.

### 프로젝트와 전역 스킬의 역할

C는 프로젝트의 `AGENTS.md`와 `style/SKILL_BINDINGS.md`를 읽습니다. 배정표가 있으면 공통 지침과 총괄 지침을 적용합니다. 배포 스크립트는 공통 지침에 각 역할의 지침을 더하고 후속 요청에는 `follow`만 더합니다. 배정표가 필수인 프로젝트에서는 누락 시 중단합니다.

Mac에서 Remotion을 사용하려면 [Google Chrome](https://www.google.com/chrome/)을 먼저 설치하세요. 선택 사항인 HyperFrames는 Bun 전역 설치를 우선하고 npm 전역 설치도 지원합니다. 도구는 영상 프로젝트에서 관리합니다. Git 복제에는 기존 Run과 Orca 세션이 포함되지 않습니다.

1. 로컬 Orca에서 **영상 프로젝트 폴더**를 엽니다. Orca CLI, `orca-cli`와 `orchestration` 스킬, FFmpeg, 프로젝트에 필요한 렌더링 도구를 준비합니다. 각 모델을 구독 계정으로 사용할 수 있어야 합니다.
2. `input/01.mp4`, `input/02.mp4`처럼 촬영 순서대로 번호를 붙입니다. 참고 영상은 프로젝트의 `references/`에 둡니다. [기본 연출 기준](references/brief.md)에서 참고 영상과 가중치를 확인할 수 있습니다.
3. C 세션에 아래처럼 요청합니다. 프로젝트에 같은 이름의 스킬이 있으면 전역 설치본의 `SKILL.md` 경로를 명시하세요.

```text
$ensemble-flow input/의 합주를 촬영 순서대로 편집해 주세요.
베이스 솔로에서 드럼과 시선을 주고받는 순간은 와이드로 남겨 주세요.
곡명을 모르면 임시 제목을 쓰고 완성본 기준으로 챕터를 만들어 주세요.
```

촬영 분량이 많으면 “분석 전에 대량 색인부터 해 주세요”를 덧붙입니다. 중단한 작업은 `$ensemble-flow Run <run-id> 이어서 진행해 주세요`로 재개합니다.

## 분석부터 납품까지

![Neon의 분석을 Opus와 Astra가 각자 연출안으로 만들고, Astra가 통합한 편집본을 두 새 세션이 검토하는 흐름](assets/workflow.svg)

각 Run의 작업 폴더는 `work/ensemble-flow/<run-id>/`입니다. 다음 단계에는 필요한 파일 경로와 구간 ID만 전달합니다.

| 단계 | 작업과 인계 내용 | 주요 파일 |
|---|---|---|
| 분석 | [H](references/ingest.md)가 색인을 만들었다면 [A](references/analysis.md)가 이를 참고해 실제 연주 구간을 결정합니다. 각 구간에 고유한 `cueId`를 붙입니다. | `analysis/index.md`, `analysis/S001.tsv`, `analysis/references.md` |
| 연출 | [B](references/opus.md)와 [C](references/astra.md)가 같은 분석을 바탕으로 따로 씁니다. C는 자기 안을 저장한 뒤 B의 안을 읽습니다. | `direction/opus.md`, `direction/astra.md` |
| 구현 | [C](references/edit.md)가 하나의 콘셉트를 고르고 두 안에서 어울리는 장면을 모읍니다. 렌더링 전에 B에게 빠진 아이디어를 한 번 묻습니다. | `direction/edit.tsv`, `cut/v01/candidate.mp4`, `cut/v01/timeline.tsv` |
| 리뷰 | [D](references/creative.md)와 [E](references/editorial.md)가 각각 완성본 시각과 근거를 붙여 최대 다섯 가지 의견을 남깁니다. | `review/v01/creative.md`, `review/v01/editorial.md` |

예를 들어 피아노가 마지막 음을 길게 끌 때 드러머가 고개를 끄덕였다면, B는 그 반응을 보여 줄 순간을 고르고 C는 두 사람이 함께 보이는 구도를 정합니다. D는 시선을 옮길 여유가 있었는지, E는 화면이 바뀔 때 피아니스트의 손이 가려졌는지 살핍니다.

[C의 수정 기준](references/finish.md)에 따라 가림·화면·싱크는 E가, 호흡과 반응은 D가 다시 봅니다. 영향이 겹치거나 불명확하면 둘 다 참여합니다. v03 검토 후 심각한 결함이 남으면 마스터 확정을 보류합니다.

완성본은 `output/ensemble-flow/<run-id>/`의 **`master.mp4`**와 **`chapters.txt`**입니다. 챕터는 편집본의 00:00부터 시작합니다. 원본과 이전 편집본을 보존하며 YouTube에 자동으로 게시하지 않습니다.

## Orca에서 작업을 주고받는 방식

![기존 Codex 세션이 Run을 만들고 dispatch.sh를 통해 역할별 Task를 배정한 뒤 공유 폴더에서 결과를 읽는 구조](assets/orca.svg)

**Run**은 편집 프로젝트 한 번의 실행 단위입니다. **Task**는 한 역할에 맡긴 일이고 **Dispatch**는 그 일을 특정 세션에 배정한 기록입니다. 재시도할 때는 같은 Task에 새 Dispatch가 생깁니다.

| 순서 | C와 Orca가 하는 일 |
|---|---|
| 1. 시작 | C가 `orca orchestration run-create`로 로컬 Run을 하나 만들고 `run.json`에 응답을 저장합니다. 재개할 때는 기존 Run을 찾습니다. |
| 2. 배정 | C가 `dispatch.sh`에 `ingest`(선택), `analysis`, `direction`, `review v01`을 단계별로 전달합니다. `direction`은 B만 시작합니다. `review v01`은 D와 E를 병렬로 시작합니다. |
| 3. 실행 | 스크립트가 역할 지침과 입출력 경로를 `dispatch/<role>/packet.md`에 쓰고 `worker-start --worktree current`로 전달합니다. 모든 세션이 작업 폴더를 공유하므로 열람 범위는 역할 지침에 의존합니다. |
| 4. 완료 | `receipt.json`은 요청 기록입니다. C는 Orca의 알림을 기다렸다가 해당 Task의 `worker_done`이 성공했을 때만 결과를 읽습니다. |
| 5. 후속 요청 | C가 `follow`로 기존 Dispatch에 필요한 구간과 결과 경로를 전달합니다. 최초 리뷰를 다시 실행하지 않습니다. |

<details>
<summary>작업이 중단됐을 때 C가 확인할 명령</summary>

영상 프로젝트 루트에서 `S`는 스킬 폴더의 절대 경로, `R`은 해당 Run 작업 폴더의 절대 경로입니다. 상태가 불분명할 때만 아래 두 목록을 대조합니다.

```bash
run_id="$(basename "$R")"
orca orchestration task-list --environment local --run "$run_id" --json
orca orchestration worker-list --environment local --run "$run_id" --json
```

요청 기록이 없거나 명령이 오류로 끝났어도 작업이 진행 중일 수 있습니다. 실패가 확인되고 Orca가 복구를 허용하면 원인을 해결한 뒤 해당 Task ID와 가장 최근에 실패한 Dispatch ID로 한 번만 재시도합니다.

```bash
bash "$S/scripts/dispatch.sh" "$R" retry "$task_id" "$failed_dispatch_id"
```

이미 성공한 작업은 유지합니다. 필수 분석을 확보하지 못하면 중단합니다. 모델 대체, 유료 API 전환, 공동 연출자나 리뷰어 생략에는 사용자 승인이 필요합니다. 자세한 절차는 [SKILL.md](SKILL.md)를 따릅니다.

</details>

### 시작 전 실패와 미전송

기존 Task 실패는 위 retry 절차를 따릅니다. Task가 만들어지지 않았거나 후속 요청이 전송되지 않았다는 증거가 있으면 C가 [복구 기록](SKILL.md#recover-one-unissued-request)을 남깁니다. 예를 들어 E만 시작하지 못했다면 `bash "$S/scripts/dispatch.sh" "$R" recover-start editorial`, 누락 확인이 미전송됐다면 `bash "$S/scripts/dispatch.sh" "$R" recover-follow opus-omissions`을 해당 건에 한해 한 번 사용합니다. 상태가 불명확하면 멈춥니다. 진행 중인 Run을 마친 후 전역 스킬을 교체하세요.
