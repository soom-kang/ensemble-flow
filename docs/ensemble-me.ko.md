# 두 저장소가 만나는 지점

[English](ensemble-me.md) · **한국어** · [Ensemble Flow](README.ko.md)

Ensemble Flow는 역할과 순서, 사용자에게 묻는 시점을 정합니다. [Ensemble Me](https://github.com/soom-kang/ensemble-me)는 연출 방향과 제작 도구, 원본을 가지고 있습니다. 영화를 만들 때는 Orca에서 Ensemble Me를 엽니다.

![제작실에서 청취용 클립과 측정값을 만들면 귀가 음악 지도를 씁니다. 감독은 S002의 42초에 들리는 드럼의 화답을 참고해 편집 계획을 세우고 720p로 렌더링합니다.](figures/ensemble-me.ko.svg)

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

여기까지 하면 제작실이 준비됩니다. 전역 스킬을 아직 설치하지 않았다면 [스킬 설치](setup.ko.md#스킬-설치)를 따라 하세요.

## 프로젝트가 갖춰야 할 것

진행은 시작할 때 아래 파일을 확인합니다. 하나라도 없으면 무엇이 없는지 알리고 멈춥니다. 다른 영상 프로젝트도 이 파일을 갖추면 사용할 수 있습니다.

| 파일 | 하는 일 | 읽는 역할 |
|---|---|---|
| `AGENTS.md` | 바꿀 수 없는 고정 규칙 | 진행, 감독 |
| `style/DIRECTION.md` | 사용자가 원하는 방향과 그동안 한 말 | 감독 |
| `style/VISUAL_QA.md` | 관객이 보고할 내용 | 관객 |
| `workshop/workshop.py` | 화면 확인, 렌더링, 조립, 승인 기록 | 진행, 감독 |

`workshop.py`는 `still`, `render`, `map`, `assemble`, `approve` 명령을 제공해야 합니다. 사용법은 [Ensemble Me의 제작실 안내](https://github.com/soom-kang/ensemble-me/blob/main/workshop/README.md)에 있습니다.

### 두 사본의 지원 형식 맞추기

설치한 스킬과 영상 프로젝트는 Mac에 따로 저장되며, 한쪽을 업데이트해도 다른 쪽은 바뀌지 않습니다. 새 영화를 시작하기 전에 스킬의 `SKILL.md`와 프로젝트의 `workshop/README.md`에 모두 `Ensemble format 2`가 적혀 있는지 확인하세요. 한쪽이라도 없으면 두 사본이 맞지 않으므로 새 영화를 시작하지 않습니다.

이 형식은 새 Run에 쓰며 `songs.json`의 모든 곡에 `"format": 2`가 있습니다. 이 값이 없는 Run은 악기 이름을 연주자 이름으로 쓰던 옛 파일을 그대로 두고, 시작한 도구 버전으로 마칩니다. 한 Run에 두 형식을 섞지 않습니다.

## Run 폴더 안에 남는 파일

진행은 로컬 Orca가 Run을 만들 때 보낸 응답을 `work/ensemble-flow/<run-id>/run.json`에 저장합니다. 아래 경로는 이 Run 폴더를 기준으로 합니다.

[드럼이 베이스에 화답하는 예시](workflow.ko.md)에서 두 번째 곡 `S002`의 42초 지점은 음악 지도와 편집 계획에 모두 42초로 기록됩니다. 두 파일 모두 곡이 시작한 순간부터 시간을 잽니다.

| 단계 | 파일과 명령 |
|---|---|
| 준비 | [작성 지침](../references/brief.md)에 따라 `brief.md`에 사용자 요청과 GUEST를 포함한 연주자 표기를 그대로 적습니다. 이름이 모호하면 먼저 묻습니다. `players.json`에는 사람마다 `P01` 같은 ID를 주고, 사용자가 적은 이름과 악기, 1920×1080 기준의 가로 범위와 오려 낼 영역을 적습니다. `songs.json`에는 테이크마다 항목을 하나씩 만들고 원본 파일이 갈리면 구간을 나눕니다. `players`에 참여한 사람의 ID를 모두 적고 `lineupStatus`를 `confirmed`나 `pending`으로 둡니다. |
| 청취 | `map prepare`가 MP3 클립과 `music/listen/index.json`을 만듭니다. `map measure`는 합주 전체의 박자, 타격, 세기를 재며 연주자는 가리지 않습니다. 귀는 측정값을 그대로 두고 `music/S002.json`에 곡 구조와 역할, 주요 순간, 측정한 박자를 어디까지 믿을 수 있는지를 더합니다. `pending`인 곡은 기다립니다. |
| 연출 | `film/concept.md`에 작품 구상을 적습니다. 곡마다 `film/S002/plan.json`을 만들고 필요하면 `gfx/`와 `look.h`를 추가합니다. 계획의 `who`는 화면에서 보호할 사람, `follow`는 반응할 소리를 정하고, `cues`는 이 곡의 순간을 확정하거나 더합니다. `still --strip`으로 움직임을 확인하고 `renders/720.mp4`로 렌더링합니다. |
| 조립 | `assemble`은 바뀌지 않은 곡을 재사용하고 `previews/pNN/`에 `film.mp4`, `chapters.txt`, `inputs.json`을 만듭니다. 최종본을 만들기 전에 [승인 절차](review.ko.md)를 따릅니다. |

## 각 세션이 받는 지침

`scripts/dispatch.sh`는 역할에 맞는 [references/](../references) 문서와 작업 폴더를 묶어 새 세션에 보냅니다. 프로젝트의 스킬 목록은 붙이지 않습니다. 감독은 설치된 스킬과 참고 영상을 필요할 때 스스로 고릅니다.

- **감독**은 자기 폴더 안에서 계획과 그래픽, 효과 코드를 자유롭게 만듭니다. 공용 도구를 바꾸고 싶으면 복사해서 고칩니다.
- **관객**은 전편과 챕터, 연주자 표기만 받습니다. 감독의 콘셉트와 계획, 코드는 열지 않습니다.
- **진행**은 연출을 고치지 않습니다. 사용자의 말을 그대로 감독에게 전합니다.

[이전 · 한 순간이 영화에 남기까지](workflow.ko.md) · [처음으로](README.ko.md) · [다음 · Orca 작업 배정과 후속 요청](dispatch.ko.md)
