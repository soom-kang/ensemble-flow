![Ensemble Flow — 트럼펫, 더블베이스와 드럼](../assets/cover.png)

# <img src="../assets/mark.svg" width="30" alt=""> Ensemble Flow

[English](../README.md) · **한국어** · [MIT](../LICENSE)

Ensemble Flow는 고정 카메라로 찍은 재즈 합주를 원음 그대로 살린 한 편의 영화로 만들고, 곡별 시작 시각을 정리합니다. **감독 한 명이 영화를 끝까지 만듭니다.** 사용자는 720p 미리보기를 보고 의견을 말하고, 승인하면 1080p 최종본을 만들기 시작합니다.

Ensemble Flow는 로컬 Orca에서 작업을 배정하고 검토 순서를 안내하는 스킬입니다. 제작 도구와 연출 방향은 영상 프로젝트가 제공합니다. [Ensemble Me](https://github.com/soom-kang/ensemble-me)가 기준 프로젝트이며, 렌더 엔진이 한 곡의 미리보기를 약 1~2분에 만듭니다.

## 영화 만들기

로컬 Orca에서 영상 프로젝트를 엽니다. 처음 연 Codex 세션에서 `gpt-6.3-astra`와 `xhigh`를 선택하세요. 처음 사용한다면 [설치와 준비](setup.ko.md)를 먼저 읽어 주세요.

```text
$ensemble-flow
Trumpet SOOM · Bass GUEST · Drums JIN
베이스 솔로에 드럼이 화답하면 드러머도 화면에 남겨 주세요.
```

첫 곡, 전편, 최종본을 차례로 확인합니다. 전편을 승인하면 바로 1080p 렌더링이 시작됩니다. 완성본 `master.mp4`와 곡별 시작 시각 `chapters.txt`는 `output/ensemble-flow/<run-id>/`에 저장됩니다. 온라인에 게시하지 않습니다.

## 누가 무엇을 하나요?

| 역할 | 모델 | 하는 일 |
|---|---|---|
| 진행 | `gpt-6.3-astra` `xhigh` | 재료를 준비하고 미리보기를 보여 주고 완성본을 전달합니다. 연출은 정하지 않습니다. |
| 색인 | `gemini-helium` `medium` | 요청할 때만 대량 촬영분을 구간별로 분류합니다. |
| 귀 | `gemini-4-neon` `high` | 모든 곡을 듣고 음악 지도를 씁니다. |
| 감독 | `claude-opus-5-6` 또는 `gpt-6.3-astra` `xhigh` | 콘셉트, 카메라, 그래픽, 코드, 렌더링과 수정을 맡습니다. |
| 관객 | 감독을 맡지 않은 쪽의 모델 `high` | 첫 전편 미리보기를 한 번 봅니다. |

![진행이 재료를 준비하고 귀가 전곡을 듣습니다. 감독이 첫 곡과 나머지 곡을 만들고, 진행이 전편을 조립하고, 관객이 한 번 봅니다. 사용자는 첫 곡, 전편, 최종본을 보고 답합니다.](figures/overview.ko.svg)

[HTML](figures/overview.ko.html) · [SVG](figures/overview.ko.svg) · [PNG](figures/overview.ko.png)

감독을 정하기 전이라면 두 감독이 같은 곡을 차례로 만듭니다. 사용자는 번호만 보고 한 편을 고릅니다. 이미 감독을 정했다면 한 편만 봅니다. 어느 경우든 답을 받기 전에는 다른 곡을 만들지 않습니다.

이어서 작업하려면 처음 제작을 요청한 세션에 `$ensemble-flow Resume Run <run-id>`를 입력하세요. 스킬은 진행 중인 Run을 마친 뒤에 업데이트합니다. 1.x로 만든 Run은 끝난 작품이므로 이어서 만들지 않습니다.

## 안내

| 문서 | 내용 | 도식 |
|---|---|---|
| [Ensemble Flow의 구조](architecture.ko.md) | 역할별 권한과 Orca 기록, 코드가 확인하는 범위 | [SVG](figures/architecture.ko.svg) · [HTML](figures/architecture.ko.html) |
| [AI 역할과 모델 설정](models.ko.md) | 역할별 모델과 추론 강도, 투입 조건 | [SVG](figures/models.ko.svg) · [HTML](figures/models.ko.html) |
| [한 순간이 영화에 남기까지](workflow.ko.md) | 드럼의 화답이 화면에 나오기까지, 첫 곡 비교와 선택 | [SVG](figures/workflow.ko.svg) · [HTML](figures/workflow.ko.html) |
| [두 저장소가 만나는 지점](ensemble-me.ko.md) | 프로젝트 파일과 음악 지도, 제작 도구 | [SVG](figures/ensemble-me.ko.svg) · [HTML](figures/ensemble-me.ko.html) |
| [Orca에서 작업 배정하기](dispatch.ko.md) | 지시문과 요청 기록, 같은 세션에 이어서 요청하는 법 | [SVG](figures/dispatch.ko.svg) · [HTML](figures/dispatch.ko.html) |
| [영상 프로젝트에서 시작하기](setup.ko.md) | 설치와 첫 요청, 업데이트와 백업 | [SVG](figures/setup.ko.svg) · [HTML](figures/setup.ko.html) |
| [미리보기부터 승인까지](review.ko.md) | 관객 의견과 전편 승인, 최종본 전달 | [SVG](figures/review.ko.svg) · [HTML](figures/review.ko.html) |
| [다시 요청하기 전에](recovery.ko.md) | 재개와 실패 확인, 미전달 요청 복구 | [SVG](figures/recovery.ko.svg) · [HTML](figures/recovery.ko.html) |

## 파일

- [SKILL.md](../SKILL.md): 역할, 흐름, 복구 방법
- [references/](../references): 역할별 지침. [요청 정리](../references/brief.md), [귀](../references/ears.md), [감독](../references/director.md), [비교 제작](../references/trial.md), [관객](../references/audience.md), [미리보기와 전달](../references/deliver.md), [대량 색인](../references/ingest.md)
- [scripts/dispatch.sh](../scripts/dispatch.sh): 역할마다 새 세션을 시작합니다.
- [scripts/install.sh](../scripts/install.sh): 이 사본을 `~/.agents/skills/ensemble-flow`에 설치하고 이전 설치본을 보관합니다.

v1.1.3의 안내는 [v1.1.3 태그](https://github.com/soom-kang/ensemble-flow/tree/v1.1.3/docs)에 있습니다. [설계와 검토 기록](superpowers/)은 작성 당시의 판단이며 지금의 작업 지침이 아닙니다.
