# P1 독립 리뷰와 구현 시 보완 기준

[상세 계획 P1](2026-12-21-ensemble-flow-v0.2.2.md) · Git blob 94888f986c4a84305297419a8f5163359e7598c2 · 2026-12-21

## 독립 판정

sharpen-cold-review, comprehension, **gaps_present**. Claude CLI를 /private/tmp에서 새로 1회 호출했다. safe-mode, 도구 비활성화, strict MCP, 세션 저장과 자동 메모리 비활성화, 사용자 지정 시스템 지시를 사용했다. 요청 effort는 xhigh, 응답 modelUsage는 claude-opus-5-5였다. 번호를 붙인 P1 1~252행만 제공했다. 리뷰어는 전부 읽었다고 보고했다. 이전 대화, 설계안, 저장소, 이전 판정, 실행 로그는 포함하지 않았다.

리뷰어는 프로젝트 갱신 없이 전역 스킬을 업데이트하고 실패한 역할을 복구해 영상 제작과 검토까지 진행하는 엔지니어용 계획으로 이해했다. F1의 종료 코드와 M1의 checkout 절차는 대체로 추적했지만 M1의 교체 시점, M3·M4의 완료 판단과 형식에 추측이 필요하다고 판정했다. 아래 표의 가운데 열은 리뷰 요약이며 오른쪽은 작성자의 보완안이다. 코드 검증이나 추가 독립 판정은 없다.

## 구현 시 함께 적용할 기준

| 순위 | Opus 지적과 P1 행 | 작성자 보완안 |
|---|---|---|
| 1 | M3·M4의 정지 조건과 정적 검사 범위 154–220 | 아래 종료 기준을 적용한다. 실사 전 판정은 문서·소스 대조까지만 인정한다 |
| 2 | M1 설치 직전 사람의 확인과 무인 실행 혼재 141 | 아래 설치 순서를 적용한다. 원격 checkout을 사람이 읽을 때까지 대기하는 동작은 두지 않는다 |
| 3 | 바인딩·배치·편집 기록·렌더 범위의 의미 16, 68, 117–123, 180, 218 | 아래 용어와 기록 형식을 공통 사용한다 |
| 4 | F1 stub의 전제와 잘못된 실패 통과 42–93 | 아래 회귀 조건을 기존 예제에 추가한다 |
| 5 | 역할 문자와 경로 대응 18, 91, 123 | H=ingest, A=analysis, B=opus, D=creative, E=editorial, C=coordinator. astra.md는 C 자신의 제안 지침이며 worker가 아니다. common은 공통, follow는 제한된 후속 지침이다 |
| 6 | 리뷰 산출물 생성 및 사용자 승인 시점 184–231 | 아래 확정 순서를 M4 종료와 M5 시작 사이에 적용한다 |
| 7 | 파일표와 본문의 중복·오참조 28, 122, 143, 232 | M1은 설치 파일과 AGENTS·바인딩만 수정한다. 문서 변경은 M5가 소유한다. M1의 계약 참조는 F1·F2·F3이다. F의 scripts/install.sh는 읽기 대상이다. 배포 누락이 발견되면 F3를 보류하고 수정 범위를 별도 기록한다 |
| 8 | 공간·fps·샘플 반올림·과거 문서·그래픽 수정 149–233 | C가 FFprobe duration과 M3 추정식으로 공간을 산출한다. fps는 양수 avg_frame_rate를 유리수로 해석하고 실제 PTS와 대조한다. 오디오 경계는 음수가 없는지 확인 후 floor(t × sample_rate + 0.5)를 공유한다. grep 결과에서 과거 기록과 프로젝트 자체 버전은 제외한다. graphics/index.tsx는 읽기 전용이다 |

### 종료 기준

- 기준 HEAD가 달라졌으면 두 기준 이후 변경 중 계획 대상 파일과 겹치는 부분을 먼저 읽는다. 계약이나 사용자 변경과 충돌하면 해당 작업을 멈추고 조정 대상을 남긴다. bash -n과 git diff --check는 0을 요구한다. Orca 목록 조회는 0에 더해 유효한 JSON과 Run·시도 일치가 필요하다. 조회 오류나 불명 상태에서 발송하지 않는다.
- M에서 이 계획이 요구하는 사전 검토는 직접 읽기다. py_compile, tsc, 별도 검증 스크립트나 테스트를 실행 단계로 추가하지 않는다. M3는 preset import, 입력 거부, PTS 단위, 두 자식 프로세스 회수, 부분 출력 격리를 각각 소스에서 추적한다. 확인할 수 없는 분기는 수정 전까지 보류한다. 실제 실행은 종료 0과 동일 프레임 수·fps·크기·시작점 확인이 모두 필요하다.
- M4는 ATTEMPT 유무 양쪽에서 실제 media, probe 대상, entry, 출력과 권한을 추적한다. composition은 현재 시도 entry가 등록한 Composition의 id와 동일한 문자열이다. Studio에서 해당 ID를 선택해 정상 미리보기를 확인하고 종료한다. render는 종료 0과 해당 시도의 새 renders/picture.mp4, 직접 재생한 싱크가 필요하다. 실패 시 확정 금지. 실사 권한이 없으면 영상 결과는 미확인이다.

### 설치 순서

진행 중인 Run이 없는 상태에서 M 설치 진입점은 ~/.agents 아래에 mkdir로 ensemble-flow-install.lock 디렉터리를 배타적으로 만든다. 잠금이 있으면 비정상 종료하고 삭제하지 않는다. 자신이 얻은 빈 잠금만 기존 EXIT trap에서 rmdir로 해제한다. 비정상 종료로 남은 잠금은 설치 작업 종료를 운영자가 확인하기 전까지 유지한다. 전역 installer 직접 실행과 동시 사용하지 않는다.

main 반영 전에 담당자가 F3 계약을 읽어 확인한다. 설치기는 원격을 한 번 확정하고 교체 전 선택된 checkout의 필수 파일 존재·가독성과 Git 성공 여부를 검사한다. 동작 계약은 C가 새 Run 전에 직접 재확인한다. 불일치는 제작 중단 및 X1 복원 사유다. 설치 로그에 SHA가 나타나는 시점은 선택 단계이고 전역 installer 종료 0 뒤에만 성공이다.

### 용어와 회귀 조건

- AGENTS.md의 필수 표식은 `<!-- ensemble-flow: require-bindings -->`이다. 배치는 동일 Run, Task, Dispatch, 역할, agent, model, effort와 원 packet의 대응이다.
- R/direction/edit.tsv 열은 cueId, action, crop, motion, text, timing, origin 순서다. origin 예시는 `v02/a01 | 12.0–15.1s | hands visible | E checked | audio unassessed`다. B-1은 투명 레이어 합성, B-2는 사용자가 B-1을 시청하고 명시적으로 승인한 뒤의 장면별 엔진 선택이다. SOURCE는 미지정 시 가장 낮은 번호의 MP4를 선택하는 파일명이다. 출력 fps를 증명하지 않는다.
- F1은 F에서 시작해 임시 프로젝트 루트로 이동한다. 기존 dispatcher는 절대 R과 현재 프로젝트 경로 관계를 검사한다. 이 격리 사례에는 별도 바인딩·실제 run.json이 필요 없다. ORCA_CLI_COMMAND는 stub 절대 경로로 지정한다. stub의 calls는 임시 프로젝트 루트에 기록한다. worker-start 인자 중 --task-title 값에 ensemble editorial v01과 Run ID가 들어가야 한다.
- 최초 packet이 없을 때 C가 확인한 경우에만 recovery.md에 `Packet: confirmed-original`을 기록한다. P1의 테스트 L59 부근에도 그 줄을 넣는다. 확인되지 않으면 종료 2다. 두 번째 호출은 아래처럼 상태를 검사한다. 나머지 거부·send·오류 전파 사례도 F의 tests/dispatch-recovery.sh에 각각 독립된 임시 Run으로 추가한다.

```bash
status=0
bash "$script" "$R" recover-start editorial || status=$?
test "$status" -eq 2
test "$(wc -l < calls)" -eq 1
```

### 산출물 확정 순서

C는 시도 폴더의 timeline.tsv와 candidate 재생 시각을 맞춘다. 각 연주의 첫 최종 시각을 초 단위로 내려서 chapters.txt에 시각과 제목 한 쌍씩 쓴다. 00:00이 별도 오프닝이면 먼저 표시한다. 미상 제목은 Performance 01부터 순서대로 명명한다. 전환과 긴 hold를 포함한 접촉 인화 이미지를 frames/에 최종 시작 ms로 명명한다. F2 표와 상대 링크·한계·중립 질문을 같은 시도의 review.md에 쓴다. 자체 QA 후 M5 확정 → 독립 검토와 수정 → 심각한 결함이 없을 때 로컬 master와 chapters 제공 → 사용자 직접 시청 및 수락 순서다. 외부 게시 권한은 포함하지 않는다.
