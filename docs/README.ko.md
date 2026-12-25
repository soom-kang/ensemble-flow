![Ensemble Flow — 트럼펫, 더블베이스와 드럼](../assets/cover.png)

# <img src="../assets/mark.svg" width="30" alt=""> Ensemble Flow

[English](../README.md) · **한국어** · [MIT](../LICENSE)

Ensemble Flow는 고정 카메라로 찍은 재즈 합주를 한 편의 영화로 만들고, 곡별 시작 시각을 정리합니다. 녹음한 소리를 그대로 쓰거나 그 녹음에서 만든 보정본을 고를 수 있습니다. **감독 한 명이 영화를 끝까지 만듭니다.** 사용자는 720p 미리보기를 보고 의견을 말하고, 승인하면 1080p 최종본을 만들기 시작합니다.

**처음이라면 [설치와 첫 제작 요청](setup.ko.md)부터 따라 하세요.** Ensemble Flow는 로컬 Orca에서 작업을 배정하는 스킬입니다. 원본과 연출 방향, 제작 도구는 [Ensemble Me](https://github.com/soom-kang/ensemble-me) 같은 영상 프로젝트에 둡니다.

## 빠른 시작

**2.2.0 후보판**의 음향 작업은 [믹싱과 마스터링](ensemble-me.ko.md#믹싱과-마스터링)에서 확인하세요. 이미 같은 버전의 후보판을 설치했다면 3번부터 시작합니다. 후보판은 [승인한 사본의 설치 절차](../references/brief.md#pin-the-production-copy-before-creating-a-run)를 따릅니다. 아래 명령은 공개 버전을 설치합니다.

1. Git과 Node.js(npm, npx 포함)를 준비하세요. 기존 설치본이 있다면 진행 중인 Run을 모두 마치고 별도로 백업하세요.
2. 터미널에서 아래 명령으로 현재 사용자 계정에 Codex용 스킬을 설치하세요. 공개 저장소라 GitHub 로그인은 필요 없습니다.

```sh
npx skills add soom-kang/ensemble-flow -g -a codex
```

3. [영상 프로젝트와 제작 도구](ensemble-me.ko.md)를 따로 준비하고 원본을 촬영 순서대로 `input/`에 넣으세요. 새 영화를 만들려면 스킬과 프로젝트가 모두 [Ensemble format 2를 지원](ensemble-me.ko.md#두-사본의-지원-형식-맞추기)해야 합니다. 새 Run은 [Ensemble audio 1](../references/audio.md)도 필요합니다. 승인받은 후보 버전으로 제작한다면 [설치와 사본 대조](../references/brief.md#pin-the-production-copy-before-creating-a-run)를 먼저 마치세요.
4. 로컬 Orca에서 **영상 프로젝트**를 열고 새 Codex 세션에서 `gpt-6.3-astra`와 `xhigh`를 선택하세요. 아래 예시의 이름과 담당 악기를 실제 연주자에 맞게 바꿔 입력하세요.

```text
$ensemble-flow
PLAYER_A가 보컬과 기타, PLAYER_B가 기타, GUEST가 알토 색소폰을 맡았어요.
두 기타가 주고받을 때는 두 사람을 함께 보여 주세요.
```

평소 말하듯 적으면 됩니다. 한 사람이 여러 악기를 맡아도 되고, 여러 사람이 같은 악기를 맡아도 됩니다.

첫 곡에서는 영상과 소리를 따로 고릅니다. X와 Y는 같은 구간의 음량을 맞춘 소리이며 영상 번호와 무관합니다. 원음만 쓰기로 했다면 원음 유지만 확인합니다. 720p 전편의 화면과 소리를 함께 승인하면 바로 1080p 렌더링을 시작하고 승인한 AAC를 그대로 씁니다. 최종 완료는 사용자가 정합니다. 완성본 `master.mp4`와 곡별 시작 시각 `chapters.txt`는 `output/ensemble-flow/<run-id>/`에 저장됩니다. 다시 납품할 때는 새 `rNN/` 하위 폴더를 씁니다. 온라인에 게시하지 않습니다.

## 누가 무엇을 하나요?

| 역할 | 모델 | 하는 일 |
|---|---|---|
| 진행 | `gpt-6.3-astra` `xhigh` | 재료를 준비하고 미리보기를 보여 주고 완성본을 전달합니다. 연출은 정하지 않습니다. |
| 색인 | `gemini-helium` `medium` | 요청할 때만 대량 촬영분을 구간별로 분류합니다. |
| 귀 | `gemini-4-neon` `high` | 전곡의 음악 지도를 쓰고 보정본을 만들어 듣습니다. |
| 감독 | `claude-opus-5-6` 또는 `gpt-6.3-astra` `xhigh` | 콘셉트, 카메라, 그래픽, 코드, 렌더링과 수정을 맡습니다. |
| 관객 | 감독을 맡지 않은 쪽의 모델 `high` | 첫 전편 미리보기를 한 번 봅니다. |

![전곡을 듣고 음악 지도를 만듭니다. 첫 곡의 720p 시안을 승인하거나 두 편 중 하나를 고르면 전편을 만들고 관객이 한 번 검토합니다. 사용자가 720p 전편을 승인하면 1080p 최종본을 만들고 사용자가 완성 여부를 정합니다.](figures/overview.ko.svg)

[HTML](figures/overview.ko.html) · [SVG](figures/overview.ko.svg) · [PNG](figures/overview.ko.png)

처음 요청한 Codex 세션이 진행을 맡습니다. 별도로 배정된 세션은 맡은 작업만 처리합니다.

감독이 정해졌다면 첫 곡 한 편을 보고 승인하거나 의견을 주세요. 감독을 아직 정하지 않았다면 두 감독이 같은 곡을 차례로 만듭니다. 렌더링을 포함해 감독마다 최대 1시간을 씁니다. 번호만 표시된 두 편 중 하나를 고르면 그 감독이 나머지 곡을 맡습니다. 어느 쪽도 마음에 들지 않으면 이유를 함께 짚습니다.

Ensemble Me에서 한 곡의 720p 미리보기를 렌더링하는 데 약 1~2분이 걸립니다. 연출을 구상하고 편집하는 시간은 별도입니다.

이어서 작업하려면 처음 제작을 요청한 세션에 `$ensemble-flow Resume Run <run-id>`를 입력하세요. 진행 중인 Run을 모두 마친 뒤 스킬을 직접 업데이트하세요. 1.x로 만든 Run은 끝난 작품이므로 이어서 만들지 않습니다.

## 안내

| 문서 | 추천 독자 | 내용 | 도식 |
|---|---|---|---|
| 01 [Ensemble Flow의 구조](architecture.ko.md) | 전체 흐름이 궁금한 분 | 역할별 권한과 Orca 기록, 코드가 확인하는 범위 | [SVG](figures/architecture.ko.svg) · [HTML](figures/architecture.ko.html) |
| 02 [영상 프로젝트에서 시작하기](setup.ko.md) | 처음 설치하거나 업데이트하는 분 | 설치와 첫 요청, 업데이트와 백업 | [SVG](figures/setup.ko.svg) · [HTML](figures/setup.ko.html) |
| 03 [AI 역할과 모델 설정](models.ko.md) | 모델을 설정하는 분 | 역할별 모델과 추론 강도, 투입 조건 | [SVG](figures/models.ko.svg) · [HTML](figures/models.ko.html) |
| 04 [한 순간이 영화에 남기까지](workflow.ko.md) | 편집 과정을 따라갈 분 | 드럼의 화답이 화면에 나오기까지, 첫 곡 비교와 선택 | [SVG](figures/workflow.ko.svg) · [HTML](figures/workflow.ko.html) |
| 05 [두 저장소가 만나는 지점](ensemble-me.ko.md) | 영상 프로젝트를 준비하는 분 | 프로젝트 파일과 음악 지도, 제작 도구 | [SVG](figures/ensemble-me.ko.svg) · [HTML](figures/ensemble-me.ko.html) |
| 06 [Orca 작업 배정과 후속 요청](dispatch.ko.md) | 작업을 배정하는 분 | 지시문과 요청 기록, 같은 세션에 이어서 요청하는 법 | [SVG](figures/dispatch.ko.svg) · [HTML](figures/dispatch.ko.html) |
| 07 [미리보기부터 승인까지](review.ko.md) | 영상을 확인하는 분 | 관객 의견과 전편 승인, 최종본 전달 | [SVG](figures/review.ko.svg) · [HTML](figures/review.ko.html) |
| 08 [다시 요청하기 전에](recovery.ko.md) | 중단된 작업을 이어 갈 분 | 재개와 실패 확인, 미전달 요청 복구 | [SVG](figures/recovery.ko.svg) · [HTML](figures/recovery.ko.html) |

## 파일

- [SKILL.md](../SKILL.md): 역할, 흐름, 복구 방법
- [references/](../references): 역할별 지침. [요청 정리](../references/brief.md), [음향](../references/audio.md), [귀](../references/ears.md), [감독](../references/director.md), [비교 제작](../references/trial.md), [관객](../references/audience.md), [미리보기와 전달](../references/deliver.md), [대량 색인](../references/ingest.md)
- [scripts/dispatch.sh](../scripts/dispatch.sh): 역할별 세션을 시작하며 [scripts/handoff.py](../scripts/handoff.py)가 첫 곡 공개와 감독 승계를 처리합니다.
- [scripts/install.sh](../scripts/install.sh): 이 사본을 `~/.agents/skills/ensemble-flow`에 설치하고 이전 설치본을 보관합니다.

v1.1.3의 안내는 [v1.1.3 태그](https://github.com/soom-kang/ensemble-flow/tree/v1.1.3/docs)에 있습니다. [설계와 검토 기록](superpowers/)은 작성 당시의 판단이며 지금의 작업 지침이 아닙니다.
