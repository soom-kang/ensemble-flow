# 두 저장소가 만나는 지점

> **이 안내는 v1.1.3 기준입니다.** 2.0에서 역할과 흐름이 바뀌었습니다. 지금의 구조는 [SKILL.md](../SKILL.md)에 있습니다. 안내와 도식은 따로 갱신합니다.

[English](ensemble-me.md) · [한국어](ensemble-me.ko.md) · [Ensemble Flow](README.ko.md)

Ensemble Flow가 작업을 배정하고 [Ensemble Me](https://github.com/soom-kang/ensemble-me)가 연출 기준과 원본, 렌더링 도구를 제공합니다. 영상을 편집할 때는 Orca에서 Ensemble Me를 엽니다.

![C가 전역 지침과 프로젝트의 제작 기준을 한 Run에 적용합니다.](figures/ensemble-me.ko.svg)

[도식 열기](figures/ensemble-me.ko.html) · [SVG](figures/ensemble-me.ko.svg)

## Mac에서 준비하기

프로젝트를 보관할 폴더에서 시작합니다. 이미 Ensemble Me가 있으면 복제 단계는 건너뛰세요. [설치 안내](https://github.com/soom-kang/ensemble-me/blob/main/docs/README.ko.md)에 따라 Python 3.12와 uv, Node.js와 npm, FFmpeg와 FFprobe, Google Chrome을 준비합니다.

```sh
git clone https://github.com/soom-kang/ensemble-me.git
cd ensemble-me
bash scripts/install-ensemble-flow.sh
uv sync --locked
npm --prefix remotion ci
mkdir -p input references
```

이후 스킬만 업데이트할 때는 모든 Run을 마친 뒤 Ensemble Me에서 설치 스크립트만 실행하세요. `Selected main`은 설치할 커밋을 골랐다는 뜻입니다. `Installed main`과 종료 코드 0을 확인한 뒤 새 세션을 여세요. 프로젝트는 설치된 기능을 오프라인으로 확인합니다. 스킬을 업데이트할 때마다 프로젝트를 pull하거나 버전 번호를 맞출 필요가 없습니다.

## 각 세션이 받는 지침

C는 [AGENTS.md](https://github.com/soom-kang/ensemble-me/blob/main/AGENTS.md)와 [역할별 배정표](https://github.com/soom-kang/ensemble-me/blob/main/style/SKILL_BINDINGS.md)의 common과 coordinator를 읽습니다. common, coordinator, ingest, analysis, opus, creative, editorial, follow 여덟 항목이 각각 한 번씩 있어야 하며 내용이 비어 있으면 안 됩니다. 작업자는 common과 자신의 역할 지침을 받고, 후속 요청에는 common과 follow만 붙습니다. 필수 배정표가 없으면 제작을 중단합니다.

## 한 편집본을 여러 번 렌더링할 때

첫 시도에서 베이스 연주자의 손이 가려졌다면 C는 a02에서 구도를 고칩니다. 독립 검토를 받을 첫 버전은 여전히 v01입니다.

```text
cut/v01/
  attempts/a01/     media/  remotion/  renders/
  attempts/a02/     media/  remotion/  renders/
  selected-attempt.txt
  candidate.mp4     timeline.tsv     chapters.txt
  frames/           review.md
```

C는 호환되는 촬영본 전체에 Blue Jazz 색보정을 한 번 적용한 뒤 그래픽을 얹습니다. 시도마다 무음 중간본을 따로 만들고 원음을 맞춥니다. 기본 출력은 24 fps입니다. 시간이나 색상 정보가 불확실하면 멈춥니다. 변환을 위해 원본 태그를 임의로 바꾸지 않습니다.

C는 [화면 검토](https://github.com/soom-kang/ensemble-me/blob/main/style/VISUAL_QA.md#production-and-lock)를 마친 한 시도에서 다섯 항목을 복사한 뒤 마지막으로 확정 표시를 남깁니다. 일부만 복사한 상태에서는 검토를 요청하지 않습니다. 확정 후 수정은 새 버전에서 진행하고 이전 Run은 기존 폴더 구조를 유지합니다. 투명 레이어를 넘어서는 작업은 [오버레이 지침](https://github.com/soom-kang/ensemble-me/blob/main/style/OVERLAYS.md)을 먼저 확인하세요.

[다음 · 한 구간의 편집 과정](workflow.ko.md)
