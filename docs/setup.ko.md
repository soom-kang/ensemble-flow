# 영상 프로젝트에서 시작하기

> **이 안내는 v1.1.3 기준입니다.** 2.0에서 역할과 흐름이 바뀌었습니다. 지금의 구조는 [SKILL.md](../SKILL.md)에 있습니다. 안내와 도식은 따로 갱신합니다.

[English](setup.md) · [한국어](setup.ko.md) · [Ensemble Flow](README.ko.md)

전역 스킬은 계정마다 한 번 설치합니다. 원본과 편집 파일, 렌더링 도구는 영상 프로젝트에서 관리합니다.

![전역 스킬을 설치한 뒤 영상 프로젝트에서 새 Orca 세션을 엽니다.](figures/setup.ko.svg)

[도식 열기](figures/setup.ko.html) · [SVG](figures/setup.ko.svg)

## 설치 방법 선택

사용할 저장소의 Git HTTPS 접근 권한과 로컬 Orca, Orca CLI, `orca-cli`와 `orchestration` 가이드가 필요합니다. 각 모델을 구독 계정으로 사용할 수 있어야 합니다. FFmpeg와 FFprobe, 프로젝트 렌더러를 준비하세요. Mac에서 Remotion을 쓴다면 [Google Chrome](https://www.google.com/chrome/)을 미리 설치하세요.

**Ensemble Me를 사용한다면** 프로젝트 루트에서 `bash scripts/install-ensemble-flow.sh`를 실행하세요. 설치 시점에 Ensemble Flow 공식 저장소의 `main`을 한 번 선택합니다. 이후 과정은 [두 저장소 함께 쓰기](ensemble-me.ko.md)를 참고하세요.

**다른 영상 프로젝트를 사용한다면** 아래 명령으로 내려받은 스킬을 설치하세요.

```sh
git clone https://github.com/soom-kang/ensemble-flow.git
cd ensemble-flow
bash scripts/install.sh
```

설치기는 `SKILL.md`, `references/`, 작업 배정 스크립트를 `~/.agents/skills/ensemble-flow/`에 복사합니다. **영상 프로젝트**에서 Orca 세션을 새로 여세요. 같은 이름의 스킬이 있으면 전역 설치 경로를 지정하세요.

## 촬영본 준비

1. 촬영 순서대로 `input/01.MP4`, `input/02.MP4`처럼 이름을 붙입니다. 사용을 허락받은 참고 영상은 프로젝트의 `references/`에 둡니다. 이 저장소의 같은 이름 폴더에는 작업 지침이 들어 있습니다.
2. [총괄 세션과 모델](workflow.ko.md)을 선택하고 이번 합주의 악기와 연주자 이름을 짝지어 적습니다. 사진을 쓴다면 파일과 용도를 함께 알려 주세요.
3. 촬영 순서대로 편집을 요청합니다. 촬영 분량이 많아 먼저 분류하고 싶을 때만 “분석 전에 대량 색인부터 해 주세요”를 덧붙입니다.

## 업데이트와 복원

진행 중인 Run을 마치세요. 로컬 변경이 없는 Ensemble Flow의 main에서 `git pull --ff-only && bash scripts/install.sh`를 실행합니다. 설치기는 한 번에 하나만 실행하세요. 로컬 수정 사항을 포함한 기존 설치본은 `~/.agents/backups/`에 보관합니다. 교체에 실패하고 설치 경로가 비어 있으면 기존 설치본을 자동으로 복원합니다. 직접 복원해야 할 때는 현재 설치본을 별도로 보존한 뒤 확인한 백업을 빈 설치 경로로 옮기세요. 진행 중인 Run의 스킬은 교체하지 마세요.

[다음 · 두 저장소가 만나는 지점](ensemble-me.ko.md)
