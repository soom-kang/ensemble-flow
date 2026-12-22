![Ensemble Flow — 트럼펫, 더블베이스와 드럼](../assets/cover.png)

# <img src="../assets/mark.svg" width="30" alt=""> Ensemble Flow

[English](../README.md) · **한국어** · [MIT](../LICENSE)

Ensemble Flow는 고정 카메라로 찍은 재즈 합주를 원음 그대로 살린 한 편의 영화로 만들고, 곡별 시작 시각을 정리합니다. **감독 한 명이 영화를 끝까지 만듭니다.** 사용자는 720p 미리보기를 보고 의견을 말하고, 승인하면 1080p 최종본을 만들기 시작합니다.

제작 도구와 연출 방향은 영상 프로젝트가 제공합니다. [Ensemble Me](https://github.com/soom-kang/ensemble-me)가 기준 프로젝트이며, 렌더 엔진이 한 곡의 미리보기를 약 1~2분에 만듭니다.

## 영화 만들기

로컬 Orca에서 영상 프로젝트를 엽니다. 처음 연 Codex 세션에서 `gpt-6.3-astra`와 `xhigh`를 선택하세요. 처음 사용한다면 [설치와 준비](setup.ko.md)를 먼저 읽어 주세요.

```text
$ensemble-flow
Trumpet SOOM · Bass GUEST · Drums JIN
베이스 솔로에 드럼이 화답하면 드러머도 화면에 남겨 주세요.
```

첫 곡, 전편, 최종본이 나올 때마다 한 번씩, 모두 세 번 여쭤봅니다. 완성본 `master.mp4`와 곡별 시작 시각 `chapters.txt`는 `output/ensemble-flow/<run-id>/`에 저장됩니다. 온라인에 게시하지 않습니다.

## 누가 무엇을 하나요?

| 역할 | 모델 | 하는 일 |
|---|---|---|
| 진행 | `gpt-6.3-astra` `xhigh` | 재료를 준비하고 미리보기를 보여 주고 완성본을 전달합니다. 연출은 정하지 않습니다. |
| 귀 | `gemini-4-neon` `high` | 모든 곡을 듣고 음악 지도를 씁니다. |
| 감독 | `claude-opus-5-6` 또는 `gpt-6.3-astra` `xhigh` | 콘셉트, 카메라, 그래픽, 코드, 렌더링과 수정을 맡습니다. |
| 관객 | 감독을 맡지 않은 쪽의 모델 `high` | 첫 전편 미리보기를 한 번 봅니다. |

![진행이 재료를 준비하고 귀가 전곡을 듣습니다. 감독이 첫 곡과 나머지 곡을 만들고, 진행이 전편을 조립하고, 관객이 한 번 봅니다. 사용자는 첫 곡, 전편, 최종본을 보고 답합니다.](figures/overview.ko.svg)

[HTML](figures/overview.ko.html) · [SVG](figures/overview.ko.svg) · [PNG](figures/overview.ko.png)

프로젝트의 첫 영화에서는 두 감독이 같은 곡을 하나씩 만듭니다. 사용자는 이름을 모르는 채로 하나를 고릅니다.

이어서 작업하려면 처음 제작을 요청한 세션에 `$ensemble-flow Resume Run <run-id>`를 입력하세요. 스킬은 진행 중인 Run을 마친 뒤에 업데이트합니다. 1.x로 만든 Run은 끝난 작품이므로 이어서 만들지 않습니다.

## 안내

| 문서 | 내용 | 도식 |
|---|---|---|
| [영상 프로젝트에서 시작하기](setup.ko.md) | 설치, 준비, 업데이트와 복원 | [SVG](figures/setup.ko.svg) · [HTML](figures/setup.ko.html) |
| [두 저장소가 만나는 지점](ensemble-me.ko.md) | 스킬과 영상 프로젝트가 나누어 맡는 일 | [SVG](figures/ensemble-me.ko.svg) · [HTML](figures/ensemble-me.ko.html) |
| [한 순간이 영화에 남기까지](workflow.ko.md) | 단계별 명령과 파일, 시각을 찾는 법 | [SVG](figures/workflow.ko.svg) · [HTML](figures/workflow.ko.html) |
| [미리보기부터 승인까지](review.ko.md) | 관객, 의견, 승인, 1080p 최종본 | [SVG](figures/review.ko.svg) · [HTML](figures/review.ko.html) |
| [다시 요청하기 전에](recovery.ko.md) | 재개, 재시도, 복구 | [SVG](figures/recovery.ko.svg) · [HTML](figures/recovery.ko.html) |

## 파일

- [SKILL.md](../SKILL.md): 역할, 흐름, 복구 방법
- [references/](../references): 역할별 지침. [요청 정리](../references/brief.md), [귀](../references/ears.md), [감독](../references/director.md), [비교 제작](../references/trial.md), [관객](../references/audience.md), [미리보기와 전달](../references/deliver.md), [대량 색인](../references/ingest.md)
- [scripts/dispatch.sh](../scripts/dispatch.sh): 역할마다 새 세션을 시작합니다.
- [scripts/install.sh](../scripts/install.sh): 이 사본을 `~/.agents/skills/ensemble-flow`에 설치하고 이전 설치본을 보관합니다.

v1.1.3의 안내는 [v1.1.3 태그](https://github.com/soom-kang/ensemble-flow/tree/v1.1.3/docs)에 있습니다. [설계와 검토 기록](superpowers/)은 작성 당시의 판단이며 지금의 작업 지침이 아닙니다.
