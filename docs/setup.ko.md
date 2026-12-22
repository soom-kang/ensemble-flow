# 영상 프로젝트에서 시작하기

[English](setup.md) · **한국어** · [Ensemble Flow](README.ko.md)

전역 스킬은 계정마다 한 번 설치합니다. 원본과 연출 방향, 렌더링 도구는 영상 프로젝트에서 관리합니다.

![전역 스킬을 설치한 뒤 영상 프로젝트에서 새 Orca 세션을 엽니다.](figures/setup.ko.svg)

[도식 열기](figures/setup.ko.html) · [SVG](figures/setup.ko.svg)

## 준비할 것

- 이 저장소의 Git HTTPS 접근 권한
- 로컬 Orca와 Orca CLI, `orca-cli`와 `orchestration` 가이드
- [네 역할의 모델](README.ko.md#누가-무엇을-하나요)을 구독 계정으로 쓸 수 있는 권한
- 제작 도구가 들어 있는 영상 프로젝트. [Ensemble Me](ensemble-me.ko.md)를 쓰면 됩니다.

## 스킬 설치

```sh
git clone https://github.com/soom-kang/ensemble-flow.git
cd ensemble-flow
bash scripts/install.sh
```

설치기는 `SKILL.md`, `references/`, `scripts/dispatch.sh`를 `~/.agents/skills/ensemble-flow/`에 복사합니다. 설치한 뒤 **영상 프로젝트**에서 Orca 세션을 새로 여세요. 같은 이름의 스킬이 또 있으면 전역 설치 경로를 지정하세요.

## 제작 요청

1. 원본을 촬영 순서대로 `input/01.MP4`, `input/02.MP4`처럼 이름 붙여 넣습니다. 참고 영상은 영상 프로젝트의 `references/`에 넣습니다. 이 저장소에도 같은 이름의 폴더가 있지만 역할별 지침이 들어 있는 곳입니다.
2. Codex에서 `gpt-6.3-astra`와 `xhigh`를 선택합니다. 이 세션이 진행을 맡습니다.
3. `$ensemble-flow` 뒤에 악기와 연주자 이름을 짝지어 적습니다. 이름은 적은 그대로 화면에 나옵니다. 사진을 쓴다면 파일과 용도를 함께 알려 주세요.

따로 말하지 않으면 온전히 연주한 테이크를 촬영 순서대로 모두 담습니다. 조율과 잘못 시작한 부분, 관계없는 대화는 뺍니다. 촬영 분량이 많아 먼저 분류하고 싶을 때만 “대량 색인부터 해 주세요”를 덧붙이세요.

## 업데이트와 복원

진행 중인 Run을 모두 마친 뒤, 로컬 변경이 없는 Ensemble Flow의 main에서 실행합니다.

```sh
git pull --ff-only && bash scripts/install.sh
```

설치기는 한 번에 하나만 실행하세요. 로컬 수정까지 포함한 이전 설치본은 `~/.agents/backups/`에 보관하고 위치를 출력합니다. 교체에 실패하고 설치 경로가 비어 있으면 이전 설치본을 되돌려 놓습니다. 직접 복원할 때는 현재 설치본을 따로 보관한 뒤, 확인한 백업을 빈 설치 경로로 옮기세요.

[다음 · 두 저장소가 만나는 지점](ensemble-me.ko.md)
