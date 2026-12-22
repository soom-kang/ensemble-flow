![Ensemble Flow — 트럼펫, 더블베이스와 드럼](../assets/cover.png)

# <img src="../assets/mark.svg" width="30" alt=""> Ensemble Flow

> **이 안내는 v1.1.3 기준입니다.** 2.0에서 역할과 흐름이 바뀌었습니다. 지금의 구조는 [SKILL.md](../SKILL.md)에 있습니다. 안내와 도식은 따로 갱신합니다.

**[English](../README.md) · [한국어](README.ko.md)** · [v1.1.3](https://github.com/soom-kang/ensemble-flow/releases/tag/v1.1.3) · [MIT](../LICENSE)

Ensemble Flow는 고정 카메라로 찍은 재즈 합주를 연주 순서대로 한 편에 담고, 원음에 맞춰 곡별 시작 시각을 정리합니다. 베이스 솔로에 드럼이 화답하면 두 사람을 한 화면에 담을 수 있습니다. 두 연출자가 각자 주목한 순간을 제안하고 편집자가 구도를 정합니다.

**[Ensemble Me와 함께 쓰기](ensemble-me.ko.md)** · Ensemble Flow는 작업 순서와 검토 기준을 정합니다. Ensemble Me는 촬영본과 연출 지침, 렌더링 도구를 관리합니다.

**이 문서에서** · [첫 편집](#첫-편집) · [시스템 아키텍처](#시스템-아키텍처) · [사용 안내](#사용-안내) · [Orca 작업 지침](#orca가-읽는-작업-지침)

## 첫 편집

로컬 Orca에서 **영상 프로젝트**를 엽니다. 처음 연 Codex 세션에서 `gpt-6.3-astra`와 `xhigh`를 선택하세요. 처음 사용한다면 [설치와 준비](setup.ko.md)를 먼저 읽어 주세요.

```text
$ensemble-flow
Trumpet SOOM · Bass GUEST · Drums JIN
베이스 솔로에 드럼이 화답하면 두 연주자를 함께 보여 주세요.
```

완성본 `master.mp4`와 곡별 시작 시각 `chapters.txt`는 `output/ensemble-flow/<run-id>/`에 저장됩니다. 중대한 문제가 남으면 후보 파일과 이유를 알려 드립니다. 게시 전 직접 시청하세요.

## 시스템 아키텍처

C가 한 세션에서 제작을 총괄합니다. A가 촬영본을 분석하면 B와 C가 각자 연출안을 씁니다. C는 두 제안을 합쳐 렌더링하고, D와 E는 새 세션에서 편집본을 검토합니다. H는 대량 색인을 요청할 때만 참여합니다.

![C가 전역 스킬과 프로젝트 배정표를 읽고 A, B, D, E에 작업을 맡깁니다. 로컬에서 렌더링하고 최대 v03까지 수정한 뒤 납품합니다. H는 요청할 때만 참여합니다.](figures/overview.ko.svg)

[HTML](figures/overview.ko.html) · [SVG](figures/overview.ko.svg) · [PNG](figures/overview.ko.png) · [세션 배정표](workflow.ko.md#세션-배정)

B와 D는 모두 `claude-opus-5-6`을 사용합니다. 맡은 일과 추론 강도는 다릅니다.

| 세션 | 추론 강도 | 맡은 일 |
|---|---|---|
| B | `xhigh` | 이야기를 제안하고, 렌더링 전에 빠진 아이디어를 한 번 짚습니다. |
| D | `high` | 새 세션에서 연출안을 보지 않고 확정한 편집본을 검토합니다. |

이 배정은 새 Run부터 적용합니다. 기존 Run을 재개할 때는 처음 정한 Run 계약을 그대로 따릅니다.

## 사용 안내

| English | 한국어 | SVG | HTML |
|---|---|---|---|
| [System architecture](../README.md#system-architecture) | [시스템 아키텍처](#시스템-아키텍처) | [EN](figures/overview.svg) · [KO](figures/overview.ko.svg) | [EN](figures/overview.html) · [KO](figures/overview.ko.html) |
| [Start in the video project](setup.md) | [영상 프로젝트에서 시작하기](setup.ko.md) | [EN](figures/setup.svg) · [KO](figures/setup.ko.svg) | [EN](figures/setup.html) · [KO](figures/setup.ko.html) |
| [Where the two repositories meet](ensemble-me.md) | [두 저장소가 만나는 지점](ensemble-me.ko.md) | [EN](figures/ensemble-me.svg) · [KO](figures/ensemble-me.ko.svg) | [EN](figures/ensemble-me.html) · [KO](figures/ensemble-me.ko.html) |
| [Follow one musical cue](workflow.md) | [한 구간의 편집 과정](workflow.ko.md) | [EN](figures/workflow.svg) · [KO](figures/workflow.ko.svg) | [EN](figures/workflow.html) · [KO](figures/workflow.ko.html) |
| [Who checks the revision?](review.md) | [수정본은 누가 검토할까요?](review.ko.md) | [EN](figures/review.svg) · [KO](figures/review.ko.svg) | [EN](figures/review.html) · [KO](figures/review.ko.html) |
| [Before sending anything again](recovery.md) | [다시 요청하기 전에](recovery.ko.md) | [EN](figures/recovery.svg) · [KO](figures/recovery.ko.svg) | [EN](figures/recovery.html) · [KO](figures/recovery.ko.html) |

처음 작업한 세션에 `$ensemble-flow Run <run-id> 이어서 진행해 주세요`라고 요청하세요. 전역 스킬은 진행 중인 Run을 모두 마친 뒤 업데이트하세요.

Ensemble Flow의 메이저 버전은 Ensemble Me와 맞춥니다. 마이너와 패치 버전은 각자 배포할 수 있습니다. 호환 여부는 설치된 기능을 기준으로 판단합니다.

## Orca가 읽는 작업 지침

[SKILL.md](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/SKILL.md) · [설치](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/scripts/install.sh) · [작업 배정](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/scripts/dispatch.sh) · [Ensemble Me](https://github.com/soom-kang/ensemble-me)

- [C · Brief](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/references/brief.md) — 이번 합주의 크레딧과 참고 영상 선택
- [H · Ingest](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/references/ingest.md) — 대량 촬영본 사전 분류
- [A · Analysis](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/references/analysis.md) — 연주 구간과 시각 기록
- [B · Opus](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/references/opus.md) — 이야기와 반응 제안
- [C · Astra](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/references/astra.md) — 구도와 화면 움직임 제안
- [C · Edit](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/references/edit.md) — 두 제안 통합과 편집본 확정
- [D · Creative](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/references/creative.md) — 몰입도와 호흡 검토
- [E · Editorial](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/references/editorial.md) — 손 가림, 싱크와 챕터 확인
- [C · Finish](https://github.com/soom-kang/ensemble-flow/blob/v1.1.3/references/finish.md) — 수정과 납품

<details>
<summary>설계와 검토 기록 · 작성 당시 기준</summary>

- [2026-12-21-ensemble-flow-v0.2.2-review.md](../docs/superpowers/plans/2026-12-21-ensemble-flow-v0.2.2-review.md)
- [2026-12-21-ensemble-flow-v0.2.2.md](../docs/superpowers/plans/2026-12-21-ensemble-flow-v0.2.2.md)
- [2026-12-20-ensemble-flow-cold-review.md](../docs/superpowers/specs/2026-12-20-ensemble-flow-cold-review.md)
- [2026-12-20-ensemble-flow-design.md](../docs/superpowers/specs/2026-12-20-ensemble-flow-design.md)
- [2026-12-20-ensemble-flow-review.md](../docs/superpowers/specs/2026-12-20-ensemble-flow-review.md)
- [2026-12-21-ensemble-flow-v0.2.2-design.md](../docs/superpowers/specs/2026-12-21-ensemble-flow-v0.2.2-design.md)
- [ensemble-flow-claude-review.txt](../docs/superpowers/specs/ensemble-flow-claude-review.txt)

</details>
