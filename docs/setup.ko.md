# 영상 프로젝트에서 시작하기

[English](setup.md) · **한국어** · [Ensemble Flow](README.ko.md)

한 편을 제작하는 작업을 Run이라고 합니다. Run을 시작하기 전에 계정에 스킬을 한 번 설치하고, 영화를 만들 프로젝트를 따로 준비하세요.

![공개 스킬을 npx로 설치하거나 소스 저장소에서 install.sh로 기존 설치본을 백업하며 설치합니다. 두 방법의 설치 경로는 같습니다. 설치 후 Orca에서 영상 프로젝트를 엽니다.](figures/setup.ko.svg)

[도식 열기](figures/setup.ko.html) · [SVG](figures/setup.ko.svg)

## 스킬 설치

**2.2.0 후보판을 쓸 때**는 아래 공개 설치 단계를 건너뛰세요. 승인된 설치본이 있으면 [제작 요청](#제작-요청)에서 두 사본을 대조합니다. 처음 설치하거나 교체할 때만 [승인한 로컬 저장소에서 설치](#소스-저장소에서-설치하기)하세요.

**1. 도구와 기존 설치본을 확인하세요.** Git과 Node.js(npm, npx 포함)가 필요합니다. 공개 스킬이라 GitHub 로그인은 필요 없습니다. 터미널에서 아래 명령을 실행해 저장소의 스킬 목록에 `ensemble-flow`가 있는지 확인하세요.

```sh
git --version
node --version
npm --version
npx --version
npx skills add soom-kang/ensemble-flow --list
```

`~/.agents/skills/ensemble-flow/`가 이미 있다면 진행 중인 Run을 마치고 기존 설치본을 스킬 폴더 밖에 따로 보관하세요. `npx`로 설치할 때는 자동 백업을 기대할 수 없습니다. 자동으로 백업하려면 [소스 저장소에서 설치하기](#소스-저장소에서-설치하기)를 이용하세요. 두 방법 모두 같은 경로에 설치하므로 하나만 선택하세요.

**2. Codex용 스킬을 설치하세요.** `-g`는 현재 계정의 모든 프로젝트에서 스킬을 쓸 수 있게 하고, `-a codex`는 설치 대상을 Codex로 지정합니다.

```sh
npx skills add soom-kang/ensemble-flow -g -a codex
```

`skills` 1.12.2에서 설치를 진행할지 물으면 **Yes**, 선택 사항인 `find-skills`를 추가할지 물으면 **No**를 선택하세요. 설치가 끝나면 `Installed 1 skill`이 표시됩니다. 설치 경로를 미리 확인했다면 명령 끝에 `-y`를 붙여 확인 절차를 건너뛸 수 있습니다.

**3. 설치 결과를 확인하세요.** 계정의 스킬 목록과 진행에 필요한 파일을 확인합니다.

```sh
npx skills list -g -a codex
ls ~/.agents/skills/ensemble-flow/{SKILL.md,references/brief.md,scripts/dispatch.sh,scripts/handoff.py}
```

이 버전의 CLI는 문서와 스크립트도 복사합니다. CLI가 Codex를 감지하기 전에는 목록에 `not linked`가 표시될 수 있습니다. 파일이 없거나 새 Codex 세션에서 설치한 스킬을 읽지 못한다면 제작 전에 계정과 경로를 확인하세요.

## 제작 요청

Ensemble Me에서 후보판으로 제작하기 전, 설치한 스킬과 지침 폴더, 실행 파일 두 개를 승인한 저장소와 대조한 뒤 `S="$HOME/.agents/skills/ensemble-flow"`로 고정합니다. 새 Run을 열기 전에 영상 프로젝트에서 [사본 대조 절차](../references/brief.md#pin-the-production-copy-before-creating-a-run)를 따르세요.

**4. 영상 프로젝트를 준비하세요.** [Ensemble Me의 Mac 설정](ensemble-me.ko.md#mac에서-준비하기)을 따르거나 호환되는 제작실을 준비하세요. 스킬과 프로젝트가 [같은 형식을 지원하는지](ensemble-me.ko.md#두-사본의-지원-형식-맞추기)도 확인하세요. 프로젝트에 필요한 도구와 패키지는 제작 전에 설치합니다. 로컬 Orca와 Orca CLI, `orca-cli`와 `orchestration` 가이드, [제작에 필요한 모델](models.ko.md)을 구독 계정으로 사용할 권한도 필요합니다.

Mac에서 로컬 Orca를 연 뒤 터미널에서 CLI 경로와 두 가이드를 확인하세요. 아래 명령은 제작을 시작하지 않습니다.

```sh
command -v orca
orca skills get orca-cli
orca skills get orchestration
```

첫 명령은 실행 파일 경로를, 나머지 두 명령은 각각 이름이 `orca-cli`, `orchestration`인 가이드를 출력해야 합니다. 경로가 나오지 않으면 Orca CLI 설치와 터미널의 `PATH`를 확인하세요. `skills get`을 지원하지 않으면 Orca를 업데이트한 뒤 다시 확인하세요.

프로젝트의 `input/`에 원본을 촬영 순서대로 `01.MP4`, `02.MP4`처럼 넣으세요. 참고 영상은 프로젝트의 `references/`에 넣습니다. 스킬의 `references/`에는 역할별 지침이 들어 있습니다.

**5. 로컬 Orca에서 영상 프로젝트의 루트 폴더를 여세요.** 새 Codex 세션에서 `gpt-6.3-astra`와 `xhigh`를 선택합니다. 이 세션이 진행을 맡습니다. Task와 Dispatch를 받은 별도 세션은 배정된 작업만 합니다. 의견을 남기거나 제작을 재개할 때는 처음 요청한 세션으로 돌아오세요.

**6. 제작을 요청하세요.** 연주자별 이름과 담당 악기를 알려 주세요. 이름은 화면에 나올 표기대로 정확히 적습니다. 사진을 쓴다면 파일과 용도를 함께 알려 주세요.

```text
$ensemble-flow
PLAYER_A가 보컬과 기타, PLAYER_B가 기타, GUEST가 알토 색소폰을 맡았어요.
두 번째 곡에서는 PLAYER_B가 쉬었어요.
```

둘째 줄은 알고 있을 때만 적으면 됩니다. `Trumpet PLAYER_A · Bass GUEST · Drums PLAYER_B`처럼 짧게 나열해도 됩니다. ID나 위치, 솔로 시각은 필요 없습니다. 이름이나 악기가 분명하지 않거나, 어떤 곡에 누가 참여했는지 원본으로 확인되지 않을 때만 다시 묻습니다.

같은 이름의 스킬이 여러 개라면 요청에 전체 경로를 적으세요. 예를 들어 `$ensemble-flow ~/.agents/skills/ensemble-flow/SKILL.md를 사용해 이번 합주를 편집해 주세요. Trumpet SOOM · Bass GUEST · Drums JIN`처럼 입력합니다.

따로 말하지 않으면 온전히 연주한 테이크를 촬영 순서대로 모두 담습니다. 조율과 잘못 시작한 부분, 관계없는 대화는 뺍니다. 촬영 분량이 많아 먼저 분류하고 싶을 때만 “대량 색인부터 해 주세요”를 덧붙이세요.

[첫 곡을 확인](workflow.ko.md#감독을-고르는-비교-제작)한 뒤에 나머지 곡을 만듭니다. 영상과 별개로 X나 Y를 고르거나, 비교 파일이 없다면 원음 유지를 확인해 주세요. 한 편이면 승인하거나 의견을 주세요. 두 편이면 익명으로 비교해 한 편을 고르거나, 둘 다 마음에 들지 않는 이유를 알려 주세요. 비교 제작은 두 감독이 차례로 진행하며 렌더링을 포함해 한 명당 최대 1시간을 씁니다.

## 소스 저장소에서 설치하기

아래는 공개 소스를 처음 가져올 때의 예입니다. 로컬 후보판을 설치할 때는 이미 승인한 저장소에서 마지막 줄만 실행합니다. 교체 전에는 진행 중인 Run과 배정 작업을 마치고 설치 승인을 확인하세요.

```sh
git clone https://github.com/soom-kang/ensemble-flow.git
cd ensemble-flow
bash scripts/install.sh
```

설치기는 `SKILL.md`, `references/`, `scripts/dispatch.sh`, `scripts/handoff.py`를 `~/.agents/skills/ensemble-flow/`에 복사합니다.

[install.sh](../scripts/install.sh)는 `umask 077`을 설정하고 `~/.agents/` 아래 임시 폴더에 설치할 파일을 준비합니다. 이전 설치본이 있으면 `~/.agents/backups/ensemble-flow.XXXXXX/ensemble-flow`로 옮긴 뒤 새 사본을 설치합니다. 심볼릭 링크라면 링크 자체를 옮깁니다. 백업 폴더 이름의 뒷부분은 매번 달라지므로 출력된 경로를 보관하세요. 영상 프로젝트와 제작 도구는 별도로 준비합니다.

성공하면 `Installed:` 뒤에 설치 경로가 나옵니다. `Previous installation:`은 이전 사본의 위치만 알려 줍니다. 저장소의 `install.sh`와 문서는 전역 폴더에 복사되지 않습니다. 로컬 소스 변경은 설치기를 다시 실행해야 전역 스킬에 반영됩니다. 설치 후 4단계로 넘어가세요.

## 업데이트와 복원

모든 Run을 마친 뒤 직접 업데이트하세요. `npx`로 설치했다면 기존 사본을 직접 백업하고 2단계와 3단계를 반복합니다. 소스 저장소에서 설치했다면 로컬 변경이 없는 Ensemble Flow의 `main`에서 아래 명령을 실행하세요.

```sh
git pull --ff-only && bash scripts/install.sh
```

설치 명령은 한 번에 하나만 실행하세요. 소스 저장소의 설치 스크립트만 로컬 수정까지 포함한 이전 설치본을 `~/.agents/backups/`에 보관하고 위치를 출력합니다. 교체에 실패하고 설치 경로가 비어 있으면 이전 설치본 복원을 시도합니다. 직접 복원할 때는 현재 설치본을 따로 보관한 뒤, 확인한 백업을 빈 설치 경로로 옮기세요.

[이전 · Ensemble Flow의 구조](architecture.ko.md) · [처음으로](README.ko.md) · [다음 · AI 역할과 모델 설정](models.ko.md)
