# 한 구간의 편집 과정

> **이 안내는 v1.1.3 기준입니다.** 2.0에서 역할과 흐름이 바뀌었습니다. 지금의 구조는 [SKILL.md](../SKILL.md)에 있습니다. 안내와 도식은 따로 갱신합니다.

[English](workflow.md) · [한국어](workflow.ko.md) · [Ensemble Flow](README.ko.md)

한 프레이즈나 연주자의 반응처럼 편집에 참고할 구간을 cue라고 부릅니다. 구간 ID를 따라가면 검토자가 지적한 완성본 장면을 원본에서 찾을 수 있습니다.

![베이스 솔로가 원본에서 완성본으로 옮겨지는 과정을 예로 살펴봅니다.](figures/workflow.ko.svg)

[도식 열기](figures/workflow.ko.html) · [SVG](figures/workflow.ko.svg)

## 세션 배정

| 세션 | 에이전트 | 모델 | 추론 강도 | 담당 |
|---|---|---|---|---|
| C | codex | gpt-6.3-astra | xhigh | 총괄·편집 |
| H | antigravity | gemini-helium | medium | 요청 시 대량 색인 |
| A | antigravity | gemini-4-neon | high | 연주 분석 |
| B | claude | claude-opus-5-6 | xhigh | 이야기 제안 |
| D | claude | claude-opus-5-6 | high | 감상 흐름 검토 |
| E | codex | gpt-6.3-astra | high | 타이밍·구도 검토 |

B와 D는 모델이 같지만 맡은 일이 다릅니다. B는 `xhigh`로 이야기를 제안하고, 렌더링 전에 빠진 아이디어를 한 번 짚습니다. D는 `high`로 새 세션을 열어 연출안을 보지 않고 확정한 편집본을 검토합니다. 이 표는 영상을 만드는 Run에만 적용합니다. 세션이 어떻게 연결되는지는 [시스템 아키텍처](README.ko.md#시스템-아키텍처)에서 확인하세요.

C는 처음 연 세션에서 끝까지 작업합니다. 시작 전에 프로젝트 루트, 모델, 추론 강도와 구독 계정 접근 권한을 확인하세요. 하나라도 불분명하면 멈춥니다. 허락 없이 모델을 바꾸거나 유료 API로 전환하지 않습니다.

## 연주자의 눈짓이 편집본에 남기까지

1. C는 원본과 크레딧, 예외 사항, 참고 영상 선택을 `brief.md`에 기록합니다. H는 요청받았을 때만 먼저 분류합니다. A는 같은 곡을 다시 연주한 구간도 따로 구분해 `analysis/index.md`, 곡별 TSV와 `analysis/references.md`를 작성합니다.
2. 예를 들어 원본 F001의 42초 지점에서 베이스 연주자가 드러머를 바라봅니다. A는 두 사람이 주고받는 6초를 S001-C003으로 기록합니다. 새 Run에서는 각 파일의 첫 화면이 0초입니다. 시작 시각은 포함하고 끝 시각은 제외합니다.
3. B는 두 연주자를 한 화면에 담자고 제안합니다. C는 별도로 구도를 정해 `direction/astra.md`를 저장한 뒤 `direction/opus.md`를 엽니다. C는 선택한 구도를 `direction/edit.tsv`에 기록하고 B에게 빠진 아이디어가 있는지 한 번 묻습니다.
4. 앞부분의 준비 장면 30초를 덜어내면 이 구간은 00:12~00:18로 옮겨집니다. 편집본의 `timeline.tsv`가 두 시각을 연결합니다. 같은 순간의 반응을 보여 줄 때 원음이 반복되지 않도록 합니다.

## 작업 폴더에서 찾을 파일

한 편의 제작 작업을 Run이라고 부릅니다. C는 영상 프로젝트의 `work/ensemble-flow/<run-id>/`에서 작업합니다. 아래 단계는 C가 앞선 작업 결과를 받아 가며 진행합니다. 사용자가 직접 차례로 실행할 명령 목록은 아닙니다.

| 배정 단계 | 작업 결과 |
|---|---|
| `ingest` (선택) | H가 `ingest.tsv`에 연주, 대화, 불확실한 구간을 분류합니다. |
| `analysis` | A가 곡마다 `analysis/S001.tsv` 같은 파일을 만듭니다. |
| `direction` | B만 호출합니다. C는 같은 세션에서 독립적으로 연출안을 씁니다. |
| `follow` | B가 요청서, 자신의 연출안, 통합 편집표만 보고 빠진 아이디어를 최대 세 개까지 `direction/objections.md`에 남깁니다. |
| `review v01` | D와 E가 `review/v01/creative.md`와 `review/v01/editorial.md`에 각각 의견을 남깁니다. |

## 참고 영상을 다시 사용할 때

C는 ID, 상대 경로, 파일 크기, UTC 수정 시각, 참고 목적이 모두 일치하고 근거가 남아 있을 때만 관찰 내용을 재사용합니다. A는 빠졌거나 불확실한 부분을 확인합니다. C는 근거가 있는 관찰 결과를 `work/ensemble-flow/_refs/references.md`에 합칩니다. 이전 크레딧은 가져오지 않습니다. 가중치는 연출 아이디어를 고르는 데만 씁니다.

[다음 · 수정본은 누가 검토할까요?](review.ko.md)
