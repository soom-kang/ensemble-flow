# 두 저장소가 만나는 지점

[English](ensemble-me.md) · **한국어** · [Ensemble Flow](README.ko.md)

Ensemble Flow는 역할과 순서, 사용자에게 묻는 시점을 정합니다. [Ensemble Me](https://github.com/soom-kang/ensemble-me)는 연출 방향과 제작 도구, 원본을 가지고 있습니다. 영화를 만들 때는 Orca에서 Ensemble Me를 엽니다.

![진행이 전역 스킬과 영상 프로젝트를 한 Run에서 연결합니다.](figures/ensemble-me.ko.svg)

[도식 열기](figures/ensemble-me.ko.html) · [SVG](figures/ensemble-me.ko.svg)

## Mac에서 준비하기

필요한 도구는 Ensemble Me의 [설치 안내](https://github.com/soom-kang/ensemble-me/blob/main/docs/README.ko.md#mac-준비하기)에 있습니다. 도구를 준비한 뒤 프로젝트를 보관할 폴더에서 실행합니다.

```sh
git clone https://github.com/soom-kang/ensemble-me.git
cd ensemble-me
uv sync --locked
npm --prefix remotion ci
mkdir -p input references
```

전역 스킬은 [이 저장소의 설치기](setup.ko.md#스킬-설치)로 설치합니다.

## 프로젝트가 갖춰야 할 것

진행은 시작할 때 아래 파일을 확인합니다. 하나라도 없으면 무엇이 없는지 알리고 멈춥니다. 다른 영상 프로젝트도 이 파일을 갖추면 사용할 수 있습니다.

| 파일 | 하는 일 | 읽는 역할 |
|---|---|---|
| `AGENTS.md` | 바꿀 수 없는 고정 규칙 | 진행, 감독 |
| `style/DIRECTION.md` | 사용자가 원하는 방향과 그동안 한 말 | 감독 |
| `style/VISUAL_QA.md` | 관객이 보고할 내용 | 관객 |
| `workshop/workshop.py` | 화면 확인, 렌더링, 조립, 승인 기록 | 진행, 감독 |

`workshop.py`는 `still`, `render`, `map`, `assemble`, `approve` 명령을 제공해야 합니다. 사용법은 [Ensemble Me의 제작실 안내](https://github.com/soom-kang/ensemble-me/blob/main/workshop/README.md)에 있습니다.

## 각 세션이 받는 지침

`scripts/dispatch.sh`는 역할에 맞는 [references/](../references) 문서와 작업 폴더를 묶어 새 세션에 보냅니다. 프로젝트의 스킬 목록은 붙이지 않습니다. 감독은 설치된 스킬과 참고 영상을 필요할 때 스스로 고릅니다.

- **감독**은 자기 폴더 안에서 계획과 그래픽, 효과 코드를 자유롭게 만듭니다. 공용 도구를 바꾸고 싶으면 복사해서 고칩니다.
- **관객**은 전편과 챕터, 연주자 표기만 받습니다. 감독의 콘셉트와 계획, 코드는 열지 않습니다.
- **진행**은 연출을 고치지 않습니다. 사용자의 말을 그대로 감독에게 전합니다.

[다음 · 한 순간이 영화에 남기까지](workflow.ko.md)
