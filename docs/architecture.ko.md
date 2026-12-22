# Ensemble Flow의 구조

[English](architecture.md) · **한국어** · [Ensemble Flow](README.ko.md)

로컬 Orca에서 영상 제작을 요청한 원래 Codex 세션이 진행을 맡습니다. Orca에서 Task와 Dispatch를 받은 별도 작업 세션(worker)은 배정받은 일만 합니다. `$ensemble-flow`나 `/ensemble-flow`로 영화 제작을 요청하면 Run이 시작됩니다. 사용법을 묻거나 스킬 검토를 요청할 때는 제작을 시작하지 않습니다.

![역할별 권한과 Orca 기록, 코드가 확인하는 범위](figures/architecture.ko.svg)

[도식 열기](figures/architecture.ko.html) · [SVG](figures/architecture.ko.svg)

## 누가 무엇을 정하나요?

베이스 솔로에 드럼이 화답할 때 드러머도 보여 달라고 했다고 해 볼게요. 진행은 [요청서](../references/brief.md)에 그 말을 그대로 옮깁니다. 귀는 곡이 시작되고 몇 초 뒤에 드럼이 화답했는지 적습니다. 드러머가 보이는 칸을 열지, 넓은 화면을 유지할지는 감독이 정합니다. 사용자는 미리보기를 보고 판단합니다.

| 구성 요소 | 맡은 일 | 확인할 곳 |
|---|---|---|
| 전역 스킬 | 진행이 어느 세션을 언제 열고 언제 사용자 답을 기다릴지 안내합니다. | [SKILL.md](../SKILL.md), [역할별 지침](../references/) |
| 진행 | 자료를 준비하고 작업을 배정합니다. 결과를 확인하고 사용자에게 의견을 묻습니다. | Run 폴더의 `run.json`, `brief.md`, `dispatch/` |
| 로컬 Orca | 제작 한 건(Run), 배정한 일(Task), 각 시도(Dispatch)를 관리합니다. | Orca의 Task와 작업 세션 기록 |
| 영상 프로젝트 | 원본과 연출 방향, 렌더링과 조립, 승인 기록에 필요한 도구를 제공합니다. | [Ensemble Me](ensemble-me.ko.md), `workshop/`, `style/` |

## 코드가 확인하는 범위

[dispatch.sh](../scripts/dispatch.sh)는 역할별 지침과 경로를 한 문서로 묶어 보냅니다. 이때 Run 경로를 확인하고 시도마다 폴더를 하나씩 만듭니다. Orca가 여는 세션들은 같은 작업 폴더를 공유합니다. 각자 읽고 쓸 수 있는 범위는 지침에 따라 지켜야 합니다.

진행은 작업이 성공했는지 확인하고, 비교가 끝날 때까지 감독 이름을 숨기고, 검토 단계마다 사용자 답을 기다립니다. 스크립트는 사용자가 답했는지 판단할 수 없습니다. 영상 프로젝트의 제작실(Workshop)은 최종본을 만들기 전에 승인 기록과 현재 작품을 대조합니다. 완성 여부는 사용자가 정합니다.

[처음으로](README.ko.md) · [다음 · 영상 프로젝트에서 시작하기](setup.ko.md)
