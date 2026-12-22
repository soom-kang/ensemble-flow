# 영상 프로젝트에서 시작하기

[English](setup.md) · **한국어** · [Ensemble Flow](README.ko.md)

전역 스킬은 계정마다 한 번 설치합니다. 원본과 연출 방향, 렌더링 도구는 영상 프로젝트에서 관리합니다.

![소스 저장소에서 install.sh를 실행합니다. 설치 후 Orca에서 영상 프로젝트를 엽니다.](figures/setup.ko.svg)

[도식 열기](figures/setup.ko.html) · [SVG](figures/setup.ko.svg)

## 준비할 것

- 이 저장소의 Git HTTPS 접근 권한
- 로컬 Orca와 Orca CLI, `orca-cli`와 `orchestration` 가이드
- [제작에 필요한 모델](models.ko.md)을 구독 계정으로 쓸 수 있는 권한
- 제작 도구가 들어 있는 영상 프로젝트. [Ensemble Me](ensemble-me.ko.md)를 쓰면 됩니다.

## 스킬 설치

```sh
git clone https://github.com/soom-kang/ensemble-flow.git
cd ensemble-flow
bash scripts/install.sh
```

설치기는 `SKILL.md`, `references/`, `scripts/dispatch.sh`를 `~/.agents/skills/ensemble-flow/`에 복사합니다. 설치한 뒤 **영상 프로젝트**에서 Orca 세션을 새로 여세요. 같은 이름의 스킬이 또 있으면 전역 설치 경로를 지정하세요.

[install.sh](../scripts/install.sh)는 `umask 077`을 설정하고 `~/.agents/` 아래 임시 폴더에 설치할 파일을 준비합니다. 이전 설치본이 있으면 `~/.agents/backups/ensemble-flow.XXXXXX/ensemble-flow`로 옮긴 뒤 새 사본을 설치합니다. 심볼릭 링크라면 링크 자체를 옮깁니다. 백업 폴더 이름의 뒷부분은 매번 달라지므로 출력된 경로를 보관하세요. 영상 프로젝트와 제작 도구는 별도로 준비합니다.

성공하면 `Installed:` 뒤에 설치 경로가 나옵니다. `Previous installation:`은 이전 사본의 위치만 알려 줍니다. 저장소의 `install.sh`와 문서는 전역 폴더에 복사되지 않습니다. 로컬 소스 변경은 설치기를 다시 실행해야 전역 스킬에 반영됩니다.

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

설치기는 한 번에 하나만 실행하세요. 로컬 수정까지 포함한 이전 설치본은 `~/.agents/backups/`에 보관하고 위치를 출력합니다. 교체에 실패하고 설치 경로가 비어 있으면 이전 설치본 복원을 시도합니다. 직접 복원할 때는 현재 설치본을 따로 보관한 뒤, 확인한 백업을 빈 설치 경로로 옮기세요.

[이전 · Orca에서 작업 배정하기](dispatch.ko.md) · [처음으로](README.ko.md) · [다음 · 미리보기부터 승인까지](review.ko.md)
