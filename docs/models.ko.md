# AI 역할과 모델 설정

[English](models.md) · **한국어** · [Ensemble Flow](README.ko.md)

Orca에서 제작을 요청할 원래 Codex 세션의 모델을 `gpt-6.3-astra`로, 추론 강도를 `xhigh`로 설정하세요. 새 작업 세션의 에이전트, 모델, 추론 강도는 [배정 스크립트](../scripts/dispatch.sh)가 지정합니다. Astra가 감독을 맡아도 진행과 감독은 서로 다른 세션에서 일합니다.

![역할별 모델과 추론 강도, 투입 조건](figures/models.ko.svg)

[도식 열기](figures/models.ko.html) · [SVG](figures/models.ko.svg)

| 역할 | Orca 에이전트 | 모델 | 추론 강도 | 언제 맡나요? |
|---|---|---|---|---|
| 진행 | `codex` | `gpt-6.3-astra` | `xhigh` | 처음 연 세션에서 끝까지 |
| 색인(ingest) | `antigravity` | `gemini-helium` | `medium` | 대규모 촬영분의 색인을 요청할 때만 |
| 귀(ears) | `antigravity` | `gemini-4-neon` | `high` | 전곡 지도 작성과 곡별 보정·청취 |
| 감독(Opus) | `claude` | `claude-opus-5-6` | `xhigh` | 비교 제작 또는 감독으로 지정됐을 때 |
| 감독(Astra) | `codex` | `gpt-6.3-astra` | `xhigh` | 비교 제작 또는 감독으로 지정됐을 때 |
| 관객 | `codex` | `gpt-6.3-astra` | `high` | Opus가 감독일 때 |
| 관객 | `claude` | `claude-opus-5-6` | `high` | Astra가 감독일 때 |

## 역할을 넘겨주는 순서

- [색인 담당](../references/ingest.md)은 연속된 구간과 판단의 확신도를 `ingest.tsv`에 적습니다. 어떤 테이크를 담을지는 진행이 정합니다.
- [귀](../references/ears.md)는 모든 곡의 원음을 듣습니다. 음악 지도 작성 중 귀가 들을 수 없으면 진행이 같은 지침에 따라 듣습니다. 둘 다 듣지 못하면 멈추고 사용자에게 알립니다.
- [믹싱과 마스터링](ensemble-me.ko.md#믹싱과-마스터링)에서는 같은 귀 세션이 보정본을 만들고 직접 듣습니다. 청취를 마치지 못한 후보는 제시하지 않습니다.
- 감독을 정하기 전이라면 두 [감독](../references/director.md)이 순서를 무작위로 뽑아 [같은 곡](../references/trial.md)을 차례로 만듭니다. 사용자가 고른 감독의 세션에서 작업을 이어 갑니다. 이미 정한 감독이 있으면 그 감독에게만 첫 곡을 맡깁니다.
- [관객](../references/audience.md)은 새 세션에서 첫 전편 미리보기를 한 번 봅니다. 제안을 받아들일지는 감독이 정합니다. 전편은 사용자가 승인합니다.

어떤 역할을 시작할 수 없으면 그 역할과 부족한 조건을 알립니다. 모델을 바꾸거나 유료 API를 쓰려면 먼저 사용자의 허락을 받아야 합니다.

[이전 · 영상 프로젝트에서 시작하기](setup.ko.md) · [처음으로](README.ko.md) · [다음 · 한 순간이 영화에 남기까지](workflow.ko.md)
