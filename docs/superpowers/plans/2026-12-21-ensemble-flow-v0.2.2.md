# Ensemble Flow v0.2.2 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 프로젝트를 갱신하지 않고 전역 스킬을 업데이트할 수 있게 하고, 실패한 역할만 복구하며, 한 번 보정한 영상과 원음을 보존한 채 독립 검토까지 진행한다.

**Architecture:** ensemble-flow(F)는 설치 가능한 역할 계약과 Orca 실행을 소유한다. ensemble-me(M)는 설치 진입점과 실제 렌더링을 소유한다. 두 저장소는 확정된 컷의 파일로 연결한다.

**Tech Stack:** macOS Bash, Git HTTPS, Orca local, Python 3.12, NumPy, Pillow, FFmpeg/FFprobe, Remotion, TypeScript, 설치된 Google Chrome.

**Spec:** [승인된 상세 설계](../specs/2026-12-21-ensemble-flow-v0.2.2-design.md) · 2026-12-21 · 검토본 P1

## Global Constraints

- F 기준 e815eb6, M 기준 8605e07. 모든 경로와 명령은 각 작업이 지목한 저장소 루트 기준이다. 두 루트에서 각각 `git status -sb`, `git rev-parse --short HEAD`로 변경을 먼저 대조한다. 기존 미추적 설계와 계획을 보존한다.
- 계획서는 실행 권한을 부여하지 않는다. 코드 변경은 구현 요청 후, 커밋·push·릴리스·설치·실제 Run은 각각 승인 범위에서만 진행한다. 신규 의존성, 원본 변경, 모델 대체, 자동 발송·게시, 자동 합격, 무단 B-2 확대는 금지한다.
- M에서는 검증 스크립트, 자동 테스트, fixture를 만들거나 실행하지 않는다. 직접 읽기와 실제 제작 중 허용된 FFprobe·재생만 사용한다. F의 격리된 셸 테스트는 F 안에서만 수행한다. 실제 제작 결과와 사용자 시청 승인을 분리한다.
- S는 설치된 전역 스킬의 절대 경로, R은 프로젝트 루트 아래 work/ensemble-flow/<run-id>의 절대 경로다. C는 원래 Codex 세션, H는 선택적 색인, A는 분석, B는 독립 연출, D는 감상, E는 타이밍과 구도 검토다. 기존 모델·effort 및 B와 C의 독립 제안, B 누락 확인 1회, 캐시 정책을 유지한다.
- 작업 순서는 F1 → F2 → F3, M1 → M2 → M3 → M4 → M5, 마지막 X1이다. M의 로컬 준비는 F 배포 전에 가능하다. M의 새 설치 절차 활성화는 F 변경이 공식 main에 반영된 뒤에만 한다. 미실행 항목은 사유와 함께 미확인으로 남긴다.

## 파일과 책임

| 작업 | 수정 또는 생성할 경로 | 산출물 |
|---|---|---|
| F1 | scripts/dispatch.sh, SKILL.md, tests/dispatch-recovery.sh(신규) | 단일 역할과 follow의 제한 복구 |
| F2 | references/brief.md, references/edit.md, references/creative.md, references/editorial.md, references/finish.md | 확정 컷과 변경 영향별 리뷰 계약 |
| F3 | SKILL.md, README.md | 재개, 버전, 배포 안내 |
| M1 | scripts/install-ensemble-flow.sh, AGENTS.md, style/SKILL_BINDINGS.md, M5 문서 | 고정 revision 제거 |
| M2 | AGENTS.md, style/TYPOGRAPHY.md, style/SKILL_BINDINGS.md | 원문과 표시명 |
| M3 | scripts/prepare-grade.py(신규), style/VISUAL_QA.md, style/OVERLAYS.md | 기존 preset을 부르는 제작 경로 |
| M4 | remotion/remotion.config.ts, AGENTS.md, style/VISUAL_QA.md | 시도별 입출력과 오디오 조립 |
| M5 | style/SKILL_BINDINGS.md, style/VISUAL_QA.md, README.md 및 아래 docs 목록 | 확정·검토·운영 안내 |
| X1 | 양쪽 변경 diff와 실제 허가된 제작 기록 | 전환 판단, 실패 복원 |

## A. ensemble-flow

### F1. 최초 작업 실패와 미전송 복구

- [ ] F의 기존 launch와 follow를 읽고 원 시도 폴더와 실행 폴더를 분리한다. 최초 호출 경로는 유지한다. 최초 호출과 복구가 같은 역할표에서 agent/model/effort를 얻도록 추출한다. review v01의 동시 실행은 최초 한 번뿐이다.
- [ ] 먼저 tests/dispatch-recovery.sh에서 임시 프로젝트와 임시 CLI를 만들고 다음 최소 회귀 사례를 기록한다. 실제 Orca나 M 경로를 사용하지 않는다. 아래 블록은 F 루트에서 실행할 테스트의 본문이다. F1의 명령 추가 전에는 recover-start가 실패해야 한다.

```bash
set -eu
script="$PWD/scripts/dispatch.sh"
tmp=$(mktemp -d)
trap 'rm -rf -- "${tmp:?}"' EXIT
cd "$tmp"
R="$PWD/work/ensemble-flow/run_local"
d="$R/dispatch/editorial"
mkdir -p "$d" "$R/dispatch/creative" "$R/review/v01"
printf 'untouched\n' > "$R/dispatch/creative/receipt.json"
export ORCA_CLI_COMMAND="$PWD/orca-stub"
cat > "$ORCA_CLI_COMMAND" <<'SH'
#!/bin/sh
printf '%s\n' "$*" >> calls
printf '{}\n'
SH
chmod +x "$ORCA_CLI_COMMAND"
printf 'Run: run_local\nRole: editorial\nCut: v01\nEvidence: local-before-call\nReason: missing CLI\n' > "$d/recovery.md"
bash "$script" "$R" recover-start editorial
test -f "$d/recovery-01/receipt.json"
grep -q 'ensemble editorial v01' calls
grep -qx untouched "$R/dispatch/creative/receipt.json"
if bash "$script" "$R" recover-start editorial; then exit 1; fi
test "$(wc -l < calls)" -eq 1
```

- [ ] SKILL.md에 C의 선행 판단을 명시한다. receipt·stderr·request ID, 해당 Run의 task-list와 worker-list, Orca 복구 안내를 대조한다. Task와 Dispatch ID를 구분하고 원 packet·배치·권한을 확인한다. 대기 중에는 polling하지 않는다.

```sh
orca orchestration task-list --environment local --run "$run_id" --json
orca orchestration worker-list --environment local --run "$run_id" --json
```

| 상태 | 처리 |
|---|---|
| 완료 또는 진행 중 | 다시 호출하지 않는다. 매칭되는 worker_done 성공만 결과로 채택한다 |
| Task가 생성된 뒤 실패 | 최신 실패 Dispatch와 Task에 한해 Orca 허용 후 기존 retry를 한 번 사용한다 |
| CLI 호출 전 실패가 입증됨 | C가 원인을 해소하고 원 시도 폴더에 recovery.md를 작성한다 |
| Orca가 명시적으로 미생성 또는 미전송을 확정 | 근거 ID를 기록한다. 해당 증명 수단이 없으면 호출 전 실패만 허용한다 |
| 빈 목록, receipt 누락, 단순 비정상 종료, 결과 불명 | 중단한다. 누락만으로 recovery.md를 작성하지 않는다 |

- [ ] recovery.md는 위 사례처럼 Run, Role, Cut, Evidence, Reason을 각 한 줄로 기록한다. 비리뷰 Cut은 none이다. follow에는 Role=follow, Key와 Target을 추가한다. Evidence는 local-before-call 또는 orca-confirmed-absent이며 후자는 Request 필수다. C가 사실을 확인하고 dispatcher는 필드·원 시도·대상·중복만 검사한다. 자동 판정 수단으로 취급하지 않는다.
- [ ] scripts/dispatch.sh의 기존 root 검사 뒤에 두 진입점을 추가한다. 아래 명령은 해당 실패 한 건에만 선택적으로 사용한다.

```sh
bash "$S/scripts/dispatch.sh" "$R" recover-start editorial
bash "$S/scripts/dispatch.sh" "$R" recover-follow opus-omissions
```

- [ ] recover-start는 ingest, analysis, opus, creative, editorial만 허용한다. 마지막 둘은 v01로 고정한다. recover-follow는 기존 dispatch/follow/<key>/target.txt 및 packet.md를 요구한다. key는 Bash ERE `^[A-Za-z0-9][A-Za-z0-9_-]*$`로 제한한다. 경로 이탈·symlink·배치 불일치·타깃 변경 시 거부한다. 기존 packet은 바이트 그대로 쓰고 정책을 중복 추가하지 않는다. 최초 시작 packet이 생성되기 전이라면 C가 원래 지침과 동일함을 확인한 경우에만 기존 생성기를 사용한다. 불완전한 복사본은 재사용하지 않는다.
- [ ] 모든 선행 조건 검사 후 원 폴더 아래 `mkdir "$original/recovery-01"`로 한 번만 확보한다. 그 안에 packet.md, follow의 target.txt, receipt.json, stderr.log를 쓴다. 실패해도 보존한다. CLI 상태는 그대로 반환하고 로컬 계약 위반은 2로 종료한다. 종료 0은 호출 성공만 뜻한다. 새 시도가 있으면 재개·follow 시 원 기록과 복구 기록 모두를 Orca 내 최신 유효 Dispatch와 대조한다.
- [ ] `bash -n scripts/dispatch.sh`와 `bash tests/dispatch-recovery.sh`가 각각 0인지 본다. 추가로 같은 stub에서 근거 없는 역할 및 잘못된 key 거절, 미전송 확인 후 send 1회와 원 packet 동일성, 두 번째 거부, CLI 오류 전파를 확인한다. 성공한 형제의 호출 수가 늘면 F2로 넘어가지 않는다.

### F2. 출력 경계와 재리뷰

- [ ] references/brief.md에 악기별 originalCredit, displayCredit을 허용한다. 프로젝트 규칙이 없으면 두 값은 같다. references/edit.md는 프로젝트가 정한 제작 명령과 확정 절차를 따르게 한다. 다른 프로젝트에 ATTEMPT, Blue Jazz, 표식 파일을 강제하지 않는다.
- [ ] V는 v01~v03이다. C는 R/cut/V/에 candidate.mp4, timeline.tsv, chapters.txt, frames/, review.md가 한 시도에서 확정된 뒤에만 리뷰를 요청한다. timeline.tsv의 기존 열 cueId, sourceId, inMs, outMs, finalInMs, finalOutMs는 정수 ms 반열린 구간을 유지한다.
- [ ] edit.md와 두 리뷰 지침에 review.md 본문 표를 아래와 같이 통일한다. 모든 cue, 전환과 긴 hold를 포함한다. 분할은 cueId와 finalInMs로 구분하고 제외는 omitted와 빈 시각을 쓴다.

```text
cueId | finalInMs | finalOutMs | form | lead | response | status | limits
C17   | 12000     | 15100      | solo | bass | drums    | retained | hands partly hidden
C18   |           |            | head | horn | piano    | omitted  | no final range
```

- [ ] D/E는 review.md, candidate.mp4, chapters.txt, 현재 frames/만 읽고 각자 표본을 선택한다. timeline.tsv와 시도 폴더, 제작 brief, 방향 파일, 다른 보고서, 추천 표본은 배제한다. 중립 질문, 해상도·fps·곡 시작점, 미관찰 구간을 포함한다.
- [ ] finish.md의 타임라인 불변 시 일괄 생략 문장을 교체한다. 매번 C가 먼저 확인한 뒤 아래 조건의 합집합을 적용한다. 보고자를 기준으로 배정하지 않는다.

| 변경 | 추가 검토 |
|---|---|
| 의미·길이·배치에 영향 없는 오탈자만 | 없음. 생략 공개 |
| 가림 해소, crop, split, 움직임, 글자 가독성, 색 연속성, 챕터·싱크·컷 시각 | E |
| 반응, 호흡, 유머, 음악적 공개 시점 | D |
| 타이밍과 흐름 동시 변화 또는 영향 불명 | D와 E |

- [ ] v01은 D와 E 모두, v02와 v03은 필요한 역할에만 creative-V 또는 editorial-V 키로 기존 follow를 사용한다. C가 인접 컷까지 포함한 최종 시각, 중립 기준과 제한, R/review/V/<role>.md를 명시한다. 전체 색 변경은 모든 곡을 포함한다. common + follow만 전달한다. edit.tsv origin에 근거·재확인·한계를 남긴다. v03도 요청한 리뷰를 마치며 심각한 결함이 남으면 candidate와 blocker만 제시한다.
- [ ] 문서에서 v01 양측 → v02 손 가림만 수정해 E → v03 흐름과 길이 변경으로 양측 → 싱크 미해결로 master 보류를 추적한다. 한 단계라도 최초 리뷰 재실행이나 보고서 변조가 필요하면 수정한다.

### F3. 배포와 기존 Run 호환

- [ ] SKILL.md와 README.md에 v0.2.2 및 F1·F2 계약을 반영한다. 전역 scripts/install.sh가 SKILL.md, references/, scripts/dispatch.sh를 staging하고 기존 설치를 백업·복원하는 경로를 읽는다. 테스트 파일은 배포하지 않는다.
- [ ] 새 Run 전 C의 원 세션·프로젝트·모델·effort를 확인한다. 필수 바인딩 표식이 있는 경우 common, coordinator, ingest, analysis, opus, creative, editorial, follow가 각각 한 번 존재하고 비어 있지 않아야 한다. C는 common과 coordinator만 적용한다.
- [ ] 재개 시 기존 run.json, C, brief, 원 packet, receipt와 최종 확정 컷부터 확인한다. 시작 당시 계약을 복원할 수 없으면 마지막 성공 단계와 필요한 백업을 알리고 멈춘다. 성공한 역할은 새로 시작하지 않는다.
- [ ] `bash -n scripts/install.sh`, `git diff --check`와 새 파일 직접 검토를 마친다. F가 main에 반영됐다는 증거 없이 새 설치를 안내하지 않는다.

## B. ensemble-me

### M1. 설치 시점의 main 선택과 호환성

- [ ] scripts/install-ensemble-flow.sh의 revision 상수와 버전 주석, 고정 checkout을 제거한다. 기존 mktemp, umask 077, trap, 공식 원격을 유지한다. 아래는 교체할 fetch 부분이다. checkout 오류 시 set -eu로 종료한다.

```bash
git clone --quiet --single-branch --branch main --no-tags --no-checkout \
  https://github.com/soom-kang/ensemble-flow.git "$temp/source"
sha=$(git -C "$temp/source" rev-parse --verify 'refs/remotes/origin/main^{commit}')
git -C "$temp/source" checkout --quiet --detach "$sha"
printf 'Selected main %s\n' "$sha"
```

- [ ] 실행 전 활성 Run을 마치고 설치를 직렬화한다. 교체 전 임시 checkout의 SKILL.md, scripts/install.sh, scripts/dispatch.sh, references/{brief,analysis,ingest,opus,astra,edit,creative,editorial,finish}.md를 직접 확인할 수 있도록 선택 경로를 출력한다. 필수 파일이 없거나 읽을 수 없으면 교체 전에 종료한다. C 또는 운영자가 역할별 바인딩, 제한된 follow, F1 진입점, F2 영향별 검토와 확정 컷 경로를 확인한다. 문서화된 동등 절차도 허용한다. 공식 main의 배포 전 검토에서 계약을 확인하고 설치 후 C가 새 Run 전에 다시 읽는다. 추가 승인 프롬프트나 프로젝트 SHA 목록은 두지 않는다.
- [ ] 확인한 checkout의 `bash "$temp/source/scripts/install.sh"`만 호출한다. 성공 시 SHA와 기존 백업 위치를 표시한다. 네트워크·계약·교체 오류는 실패 단계와 비정상 종료를 전달한다. 임시 경로 외의 기존 폴더를 정리하지 않는다.
- [ ] AGENTS.md와 style/SKILL_BINDINGS.md에서 버전 문구를 없앤다. 새 Run은 ~/.agents/skills/ensemble-flow/를 오프라인으로 읽는다. M1의 역할·복구·리뷰 계약과 F3의 바인딩을 확인하고 누락 시 기능명과 `bash scripts/install-ensemble-flow.sh`를 안내한다. 숫자·SHA 비교, Run 안의 clone이나 설치는 금지한다. 기존 Run은 F3 재개 규칙을 따른다.
- [ ] 직접 읽기로 원격 접근 실패가 기존 전역 설치를 건드리기 전에 종료하는지, 숫자만 바뀐 설치는 통과하는지 확인한다. 실제 업데이트는 X1에서만 한다.

### M2. Brief 단계 표시명

- [ ] AGENTS.md와 style/TYPOGRAPHY.md, style/SKILL_BINDINGS.md의 coordinator에 instrument, originalCredit, displayCredit 세 값을 기록한다. 예시는 `Bass | GUEST | GUEST`다. 매 Run 새 입력을 쓰고 원문 공백과 대소문자를 보존한다.
- [ ] remotion/src/graphics/index.tsx의 허용 범위와 영어 정책을 함께 적용한다. 누락·모호한 악기 쌍 또는 한글·악센트 등 표시 불가 이름만 A 호출 전 한 번에 묻는다. 사용자가 승인한 화면명만 displayCredit에 넣는다. pixel 글리프만 부족하면 같은 철자의 일반 서체를 쓴다.
- [ ] 문서에서 GUEST 단독은 통과하고 한글 이름과 GUEST가 같이 오면 해당 이름의 영문 표기만 확인하는지 읽는다. defineGraphics 전체 cue 등록은 registerRoot 전 모듈 로드 시 유지한다.

### M3. 보정된 제작 미디어

- [ ] scripts/prepare-grade.py는 제작용 호출부로만 추가한다. 프로젝트 루트를 import 경로에 넣어 style.presets.blue_jazz의 validate, BlueJazz를 재사용한다. CLI는 source, output, 필수 --strength(유한한 0~1)를 받는다. M4의 시도 디렉터리를 먼저 확보한 C만 호출한다. 아래는 a01의 실제 사용 형태이며 강도는 직접 비교 후 결정한다.

```sh
A="$R/cut/v01/attempts/a01"
.venv/bin/python scripts/prepare-grade.py input/01.MP4 "$A/media/01.MP4" --strength 1
```

- [ ] 원본은 brief에 허용된 input/ 번호 파일, 출력은 동일 이름의 현재 media/ 새 파일이다. C가 허가 목록을 확인하고 호출부는 해석된 경로·확장자·이름과 기존 대상 여부를 검사한다. FFprobe로 v:0의 stream과 실제 표시 프레임의 best_effort_timestamp를 time_base로 환산한다. 첫 PTS 대비 각 시각이 n/fps와 한 소스 tick 이내이고 단조 증가하는지 확인한다. 누락·불명·VFR·비양수 fps는 중단한다. validate는 짝수 크기, yuv420p, tv, bt709 matrix/transfer/primaries를 요구한다.
- [ ] 전체 사용 원본에 대해 저장 공간을 먼저 계산한다. 계획 기본값은 중간본 목표 상한 80 Mbit/s에 길이를 곱해 byte로 환산하고 20% 여유와 별도 picture·candidate·확정 복사 공간을 더한다. 이 추정은 보장이 아니다. 부족하면 필요한 용량과 경로를 제시하고 멈춘다. 기존 파일은 지우지 않는다.
- [ ] 기존 preview의 구간 제한을 제거한 전체 디코딩 경로를 구성한다. FFmpeg에 -nostdin -xerror -n, 디코더에 -noautorotate, -map 0:v:0, -fps_mode passthrough, -pix_fmt yuv420p, rawvideo를 쓴다. rawvideo 입력의 -framerate는 정확한 유리수다. 계획 기본 인코더는 무음 libx264, CRF 16, maxrate 80M, bufsize 160M, yuv420p, 동일 BT.709 tv 메타데이터다. 손상이나 색 변화가 보이면 해당 시도를 폐기 표시하고 품질과 공간을 재산정한다.

```python
grade = BlueJazz(strength)
size = width * height * 3 // 2
count = 0
while True:
    frame = decoder.stdout.read(size)
    if not frame:
        break
    if len(frame) != size:
        raise ValueError("truncated YUV frame")
    encoder.stdin.write(grade.apply(frame, width, height))
    count += 1
```

- [ ] buffered pipe와 상속 stderr를 쓰고 EOF 후 encoder 입력을 닫는다. 두 프로세스의 종료 상태, 원본·처리·출력 프레임 수와 출력 fps·크기·첫 시각 0을 확인한다. 실패 시 자식 프로세스를 회수하고 부분본을 media/에 노출하지 않는다. 같은 파일시스템의 임시 MP4를 성공 후 배타적으로 연결한다. 충돌 시 중단한다. 로그에는 원본명, 강도, fps, 프레임 수, 첫 영상·음성 PTS 차이와 중단 원인을 남긴다. 실패는 비정상 종료, 성공은 0이다.
- [ ] style/VISUAL_QA.md와 style/OVERLAYS.md에 보정본 → crop/split → 그래픽 순서를 적는다. 선택적 B-1은 동일하게 보정된 프레임을 tv BT.709에서 RGB로 변환 후 style/overlay.py의 Layer.composite(base, pts)에 전달한다. 같은 레이어나 grade를 두 번 적용하지 않는다. 실제 제작 시 피부·금관·암부·그래픽 대비를 직접 비교한다.

### M4. 시도 선택, 렌더링과 원음

- [ ] AGENTS.md와 remotion/remotion.config.ts에서 ATTEMPT 미지정 시 기존 source preview와 기존 Run의 경로를 유지한다. 지정 시 RUN_ID와 CUT를 모두 요구한다. C는 V=v01~v03 아래 a01부터 사용하지 않은 다음 번호를 선택한다. 기존 폴더를 재사용하지 않는다.

```sh
run_id=$(basename "$R")
V=v01
attempt=a01
A="$R/cut/$V/attempts/$attempt"
mkdir -p "$R/cut/$V/attempts" && mkdir "$A" && mkdir "$A/media" "$A/remotion" "$A/renders"
```

- [ ] mkdir 실패 시 해당 명령열 뒤의 제작을 중단한다. 다음 시도는 새 번호를 사용한다. 원본별로 M3을 수행하고 다른 허용 사진만 준비한다. C가 작성한 시도 전용 remotion/index.ts와 필요한 소스를 보존한다. 다음 분기를 현재 RUN_ID/CUT 검증과 결합한다. resolve, realpathSync와 경로 구분자로 각 실제 경로가 지정 루트 안인지 확인하고 링크 이탈을 거부한다.

```ts
const attempt = process.env.ATTEMPT;
if (attempt !== undefined &&
    (!RUN_ID || !CUT || !/^a(?!0+$)[0-9]{2,}$/.test(attempt))) {
  throw new Error('Invalid ATTEMPT');
}
// cut은 기존 run.json 및 CUT 검사 후 결정된다.
const base = attempt ? resolve(cut, 'attempts', attempt) : cut;
const media = attempt ? resolve(base, 'media') : input;
const entry = resolve(base, 'remotion/index.ts');
Config.setPublicDir(media);
Config.setEntryPoint(entry);
Config.setOutputLocation(resolve(base, 'renders/picture.mp4'));
```

- [ ] 기존 최상위 input 파일 목록과 FFprobe 대상도 같은 media로 옮긴다. 시도에서는 원본 fallback을 막는다. setOverwriteOutput(false), 설치된 Chrome, node_modules 해석을 유지한다. C는 composition을 등록한 ID로 설정하고 실행한다.

```sh
RUN_ID="$run_id" CUT="$V" ATTEMPT="$attempt" npm --prefix remotion run studio
RUN_ID="$run_id" CUT="$V" ATTEMPT="$attempt" npm --prefix remotion run render -- "$composition"
```

- [ ] 24 fps를 기본으로 한다. 60000/1001이 실제로 필요한 제작에서만 인코더 인자와 FFprobe의 출력 PTS를 확인한다. SOURCE 판정 오류가 입증되면 C가 composition 등록과 config 양쪽에 같은 유리수 출력률을 전달하고 60000/1001일 때 180000 timescale에서 프레임당 3003 ticks인지 확인한다. 입증되지 않으면 해당 변경을 보류한다. 출력이 불확실하면 24 fps로 재제작해 싱크를 확인한다.
- [ ] C는 A/timeline.tsv에서 실제 재생 순서와 구간을 확정한다. 여기서 A는 위 시도 경로다. 동일 재생 구간에 겹치는 반응 cue는 오디오를 추가하지 않는다. source in/out은 첫 영상 PTS 기준이다. 오디오 첫 샘플 기준 trim 시각은 각각 sourceMs/1000 + firstVideoPTS - firstAudioPTS다. PTS는 초로 환산한다. 음원이 범위를 덮지 않거나 내부 누락이 있으면 원본 시각과 길이를 기록하고 사용자 결정까지 중단한다. 녹음된 무음은 그대로 유지한다.
- [ ] 원본 오디오를 샘플 기준으로 자른다. FFmpeg atrim의 start_sample/end_sample에는 같은 경계를 동일하게 반올림한 값을 쓰고 asetpts=PTS-STARTPTS 후 재생 순서대로 concat한다. -map으로 무음 picture 영상과 연결한 오디오만 선택하고 영상은 copy, 음성은 호환 AAC로 결합해 새 candidate.mp4를 만든다. 정규화·속도 변경·무음 패딩·-shortest로 불일치를 감추지 않는다. 시작·접합부·곡 끝·마지막 프레임을 직접 듣고 본다. 미해결 싱크 오류는 확정하지 않는다.

### M5. 컷 확정과 운영 문서

- [ ] style/VISUAL_QA.md와 style/SKILL_BINDINGS.md에 시도 내부의 candidate.mp4, timeline.tsv, chapters.txt, frames/, review.md를 F2와 맞춘다. 상대 링크는 frames/만 참조한다. C가 곡별 처음·중간·끝과 모든 full/group 및 인접 컷을 검토한다. edit.tsv origin에 시도·구간·결정·한계를 남긴다.
- [ ] V 루트에 기존 확정본이 없을 때 C 한 명만 복사한다. 복사 전 origin에 선택한 시도와 복사 시작을 기록한다. 기존 항목을 덮어쓰지 않는다. 중단된 경우 같은 시도라는 기록과 일치하는 항목을 직접 대조해 빠진 파일만 보완한다. 불일치·불명은 중단한다. 완료 후 마지막에 아래 표식을 새로 쓴다.

```sh
(set -C; printf '%s\n' "$attempt" > "$R/cut/$V/selected-attempt.txt")
```

- [ ] 표식과 다섯 항목이 일치하기 전에는 리뷰하지 않는다. 이후 해당 컷은 동결한다. 기존 Run에는 표식을 소급하지 않는다. 후속 검토는 F2 기준을 적용한다. 최종 선택본의 candidate.mp4와 chapters.txt를 output/ensemble-flow/<run-id>/의 master.mp4와 chapters.txt로 함께 보존한다. 기존 납품이 있으면 중단한다. 00:00부터 곡 시작과 제목을 줄별로 확인하고 별도 오프닝·미확인 구간·독립 리뷰 생략을 공개한다.
- [ ] README.md, docs/README.ko.md, docs/{workflow,models-and-skills}{,.ko}.md와 docs/{architecture,workflow}{,.ko}.{svg,html}의 스킬 버전, 고정 커밋, 링크, 다이어그램과 내장 그림을 함께 수정한다. 공식 저장소 기본 링크와 M1 설치 명령을 사용한다. 기존 설계 이력과 M 자체 버전, 의존성 lockfile은 보존한다.
- [ ] M 루트에서 `git grep -nE '0\.2\.1|e815eb6' -- AGENTS.md README.md scripts style docs ':!docs/superpowers/**'`로 운영 문구를 직접 대조한다. 해당 스킬 고정이 없어야 한다. grep 종료 1은 일치 없음, 1 초과는 검색 오류다. 한·영 문서에서 설치, 복구, review v01, 수정과 납품을 한 번씩 따라 읽는다.

## X1. 전환과 완료 판정

- [ ] 두 저장소에서 따로 `git diff --check`, `git status -sb`, `git diff`를 검토하고 미추적 파일도 직접 읽는다. 범위 밖 변경과 민감 정보가 없음을 확인한다. 각 F/M 작업 결과는 완료, 실패, 미확인 중 하나로 남긴다.
- [ ] 승인된 F의 main 반영을 확인한 뒤 기존 Run을 종료한다. M에서 설치 승인이 있을 때만 `bash scripts/install-ensemble-flow.sh`를 실행한다. 선택된 SHA가 예상한 기능을 포함하는지 직접 확인한다. 업데이트만을 위해 M을 pull하지 않는다.
- [ ] 설치 실패 시 기존 목적지를 확인한다. 목적지가 비었다면 전역 installer의 복원 결과를 먼저 확인한다. 호환성 문제가 남으면 활동 중인 Run이 없는 상태에서 현 설치를 새 이름으로 보존하고 확인한 백업을 빈 목적지에 복원한다. 백업이 없거나 출처가 불명확하면 멈춘다.
- [ ] 다음 승인된 실사 작업에서만 아래를 관찰한다. 실제 장애를 유도하거나 사용자 미디어를 테스트 입력으로 복제하지 않는다.

| 관찰 시점 | 합격 근거 | 실패 시 조치 |
|---|---|---|
| 동일 M에서 F 업데이트 | 숫자 비교 없이 필요한 역할과 명령 확인 | M1 누락 기능 보고 |
| A 이전 | 표시명만 필요한 경우에 질문 | M2에서 보류 |
| 호환 원본과 보정본 | 한 번 보정, 동일 길이, 원음 싱크 | M3/M4 새 시도 또는 중단 |
| 자체 QA 수정 | v01 시도 분리와 최초 리뷰 한 쌍 | M5 확정 보류 |
| 한쪽 역할 실패 | 형제 미재실행, 불명 상태 미전송 | F1 근거 재대조 |
| 독립 검토 후 구도만 변경 | 해당 구간 E 검토와 보고서 보존 | F2 후속 요청 확인 |
| v03 심각한 결함 | master 없이 blocker 전달 | 사용자 결정 대기 |

- [ ] 산출물 경로, 최종 컷과 시도, 관찰 근거, 실패·미확인 범위, 별도 승인 상태를 보고한다. 계획서 검토나 코드 검토만으로 영상 제작 통과를 선언하지 않는다.
