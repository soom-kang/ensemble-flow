# Ensemble audio 1 작업 계획

2026-12-24 초안 Claude Opus 5.6 xhigh · 2026-12-25 구현 기준 개정 · 2.2.0 후보

## 2026-12-25 적용 기준

사용자가 원음 불변 규칙의 두 예외와 신규 음향 의존성 도입을 승인했다. 신규 Run의 파생 음원에만 적용한다. 기존 원본·Run·승인본은 보존한다. 아래 기준은 두 저장소가 함께 사용한다.

| 독립 리뷰 | 반영한 동작과 완료 조건 |
|---|---|
| F1 · 원음 선택 | `selected=original`이면 활성 입력은 이음 후 원음이다. 비교 당시의 `revision`, `choice`, `candidateHash`, 설정·믹스·리포트는 이력이다. 첫 곡의 기존 `mix.json.mode` 대조와 재작성을 생략한다. 비교 없는 원음이면 세 필드는 `null`이고 공통 음원 근거와 사용자 원문은 필요하다. |
| F2 · 완료 범위 | 원음도 ①에서 화면·원음, ②에서 전편, ③에서 승인 AAC 일치와 사용자 확인을 마치면 작품이 끝난다. 분리와 X/Y를 생략한 사유를 기록한다. B의 기본 출시에는 실연 분리·누출 청취, X/Y에서 B 채택, ②와 ③이 필요하다. 원음 사례만으로 Me 계획 7단계에 진입하지 않는다. C·Studio·참조는 각각 사용한 범위만 인정한다. |
| F3 · 실행 사본 | 전역 전용인 Ensemble Me에서는 설치 승인과 백업, 저장소 대조를 마친 `S="$HOME/.agents/skills/ensemble-flow"`를 쓴다. 로컬 경로를 허용하는 다른 환경에서만 `S`를 승인된 저장소의 절대 경로로 둔다. 최초 배정 전 실행 경로와 버전·내용 식별값을 `brief.md`에 고정한다. 재개 때 다르면 멈춘다. |
| F4 · 화면 수정 | 기본은 새 ②다. 1080p에만 드러난 글자·마스크 경계 등 표현 결함만, 연출·크레딧·편성·곡 순서·프레임·동기·오디오 입력과 승인 AAC가 그대로이고 수정한 720p의 해당 시점 및 다른 두 곳 이상을 대조한 경우에 한해 `approve --fix`로 ②를 생략한다. 다시 최종 조립·대조하고 ③에 알린다. 소리 변경 또는 의심이 있으면 새 ②가 필수다. |

`audio compare`가 반환한 동결 번호를 `session.json.commonRevision`에 적는다. 기존 영상이 유지되는 음향 수정에서는 새 비교 번호와 구분한다. 보정 후보는 coordinator가 성공한 귀 담당의 실제 청취 결과를 받아 `audio/<song>/heard.json`에 `mixHash`, `dispatch`, `quote`를 기록한다. `audio status`와 `audio trial`은 각각 현재 인계와 제시할 영상의 공통 음원을 대조한다.

근거 문서 [진행 설계](../specs/2026-12-24-ensemble-audio-design.md)

## 1. 범위와 담당

이 계획은 ensemble-flow의 스킬 문서와 Dispatch 절차를 바꾼다. 엔진, `workshop/README.md`, 작업 프로젝트의 `AGENTS.md`는 [ensemble-me](https://github.com/soom-kang/ensemble-me)에서 바꾼다. 두 저장소는 서로의 로컬 파일을 링크하지 않고 `Ensemble audio 1`이라는 계약 이름으로 맞춘다.

파일 수정은 이 저장소의 구현 담당이 한다. 의존성, push, 설치, 실제 제작은 사용자가 승인한다.

## 2. 명령 구분

| 구분 | 명령 |
|---|---|
| 현재 있음 | `map prepare`, `map measure`, `render`, `trial publish`, `trial choose`, `assemble`, `approve`, `assemble --final`, `scripts/dispatch.sh`, `scripts/install.sh` |
| 신규 | `audio prepare`, `audio mix`, `audio compare`, `audio status`, `audio trial` |
| 확장 제안 | `render`, `assemble`, `approve`, `assemble --final`의 audio 처리 |

`S`는 사용하는 스킬 디렉터리, `R`은 프로젝트 아래 `work/ensemble-flow/<run-id>`의 절대 경로다. 프로젝트 루트에서 `bash "$S/scripts/dispatch.sh" "$R" <phase> …`로 배정한다. 아래의 `<…>`와 `pNN`은 해당 제작의 실제 값으로 바꾼다. `w`는 `.venv/bin/python workshop/workshop.py`의 약칭이다.

## 3. 선행 조건

1. 저장소의 v2.1.0과 전역 설치본을 대조한다. 설치본에만 있는 수정이 나오면 멈추고 사용자에게 보인다.
2. ensemble-me와 `balanced`(B 차분), `control`(C 제어 전용), `studio`(별도 요청), `original`의 의미, 세 명령과 파일 위치, `key.json`, `offeredMode`, `decision`을 대조한다. `original`은 분리·믹스 없이 공통 음원만 동결하고 X/Y를 생략한다.
3. 사용할 Demucs, Pedalboard와 모델 파일은 ensemble-me에서 사전 승인을 받아 준비한다. Matchering은 레퍼런스 비교를 켠 경우에만 필요하다. 제작 중에는 설치하지 않는다.
4. [Bitwize 지침 출처와 CC0 1.0 표기](https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/f43666fb5885981e3a6bda3f40c59d3295124cea/LICENSE)를 기록하고 로컬 지침의 적용 범위를 확인한다. MCP나 Suno 의존성을 Flow에 추가하지 않는다.
5. 활성 Run과 진행 중인 Dispatch를 목록으로 만든다.

## 4. 파일별 순서

| 순서 | 파일 | 바꿀 내용 |
|---|---|---|
| 1 | `references/brief.md` | 호환 확인, 선언, 방식 요청 해석, ① 기록 형식 |
| 2 | `references/ears.md` | 음향안 작성과 청취, 두 참조 스킬의 경계, follow packet |
| 3 | `references/trial.md` | 소리와 페이드 동결, `compare`, 오디오 일치 확인, ① 문구 |
| 4 | `references/director.md` | 새 Run의 예외, 음향 파일 수정 금지, ① 이후의 선택 책임 |
| 5 | `references/audience.md` | 소리를 포함한 한 번의 시사 |
| 6 | `references/deliver.md` | ②와 ③ 표시, 소리 변경 시 재승인, AAC 대조 |
| 7 | `references/ingest.md` | 원본 불변 규칙과 충돌하는지 확인하고, 없으면 그대로 둔다 |
| 8 | `scripts/dispatch.sh`, `scripts/handoff.py` | packet의 선언과 공통 음향 식별값을 전달한다. `publish`의 두 AAC 대조·익명화, `choose`의 선택 일치·중복 복사 방지, ① 전 다른 곡 차단을 구현한다. 모델 배정은 유지한다 |
| 9 | `SKILL.md` | 전체 순서, 막힐 때의 행동, 재개 표 |
| 10 | `scripts/install.sh` | `scripts/handoff.py`도 설치하고 실행 식별값 대조에 포함한다 |

`SKILL.md`는 참조 문서가 모두 맞춰진 뒤에 고친다. 먼저 바꾸면 아직 없는 절차를 부르게 된다. 4번은 ensemble-me의 `AGENTS.md` 변경과 같은 시점에 반영한다.

산출물은 고친 파일과 v2.1.0 대비 변경 목록이다. 새 테스트, 검증 스크립트, 시험용 Run은 만들지 않는다.

## 5. packet 확인

허가된 첫 제작에서 각 Dispatch 직전에 `--print`로 보낼 내용을 읽는다. 하나라도 어긋나면 보내지 않는다.

| packet | 확인할 것 |
|---|---|
| ears 첫 청취 | `Ensemble audio 1` 표시가 있고 믹스 지시는 없다 |
| ears `S001-audio-r1` | 현재 성공한 Dispatch ID, 새 key, 첫 곡만의 쓰기 범위 |
| 첫 곡 감독 | 두 packet의 소리, 시작·끝, 페이드 값이 같다. X/Y 대응과 상대 감독 정보가 없다 |
| ears 나머지 곡 | ① 기록이 있고 방식이 `selected`와 같다 |
| 감독 follow | 음향 파일이 쓰기 범위에 없다 |
| audience | 시사본 하나만 가리키고 앞선 호출 기록이 없다 |

[현행 dispatch.sh](../../../scripts/dispatch.sh)의 packet 표시 형식은 아래와 같다. 해당 단계에 맞는 행만 읽는다. 첫 곡 ID, 담당과 preview 번호는 실제 값으로 바꾼다. 예시의 `S001-audio-r1.md`는 이미 작성된 새 packet이다.

```sh
bash "$S/scripts/dispatch.sh" --print "$R" ears
bash "$S/scripts/dispatch.sh" --print "$R" follow "$dispatch_id" "$R/packets/S001-audio-r1.md"
bash "$S/scripts/dispatch.sh" --print "$R" trial first
bash "$S/scripts/dispatch.sh" --print "$R" trial second
bash "$S/scripts/dispatch.sh" --print "$R" director opus S001
bash "$S/scripts/dispatch.sh" --print "$R" audience p01
```

`--print`는 발송 성공을 뜻하지 않는다. 추첨 전에는 감독 폴더가 자리표시자일 수 있다. v2.1.0의 `trial publish`, `trial choose`, `retry`는 이 옵션을 주어도 실행될 수 있다. 2.2.0 후보는 이 조합을 동작 전에 거부한다. `follow`의 본문은 자동 보충되지 않는다. 배정한 Task에서 성공한 `worker_done`과 결과 파일을 모두 확인한다.

## 6. 호환과 설치

| ensemble-flow | ensemble-me | 동작 |
|---|---|---|
| v2.1.0 | 음향 지원 | 기존 절차만 쓴다 |
| 새 버전 | v2.1.0 | 새 Run은 중단 안내, 기존 Run은 기존 규칙으로 재개 |
| 새 버전 | 음향 지원 | 새 Run에 음향 절차 적용 |

1. ensemble-me를 먼저 반영하고 기존 명령의 계약이 그대로인지 확인한다.
2. 진행 중인 Dispatch가 있으면 전역 설치를 미룬다.
3. F3에 따라 전역 전용 프로젝트는 후보 설치와 대조 뒤 제작한다. 로컬 실행 허용 프로젝트에서만 전역 교체 전에 저장소 경로를 사용한다.
4. 전역 후보 설치 승인 후 `bash scripts/install.sh`를 Flow 저장소에서 실행한다. 설치기가 출력한 `Previous installation` 경로를 기록하고 `~/.agents/skills/ensemble-flow/`의 `SKILL.md`, `references/`, `scripts/dispatch.sh`, `scripts/handoff.py`를 저장소와 대조한다.
5. 문제가 있으면 작업을 멈추고 새 설치를 별도 보존한 뒤 설치기가 보관한 `~/.agents/backups/ensemble-flow.*/ensemble-flow` 중 해당 백업을 원위치에 복원해 다시 대조한다. 그동안 음향 Run은 열지 않고 보존하며, 필드나 산출물을 지워 기존 Run처럼 만들지 않는다.

## 7. 첫 제작의 진행 기준

| 지점 | 진행 | 중단 |
|---|---|---|
| 시작 | README 선언과 `audio --help`가 모두 있음 | 하나라도 없음 |
| 음향안 | 보정이면 ears가 원음과 결과를 듣고 내장 검사도 통과. 원음이면 공통 소리 확인 | 청취 불가, 유효한 후보 없이 보정 진행 |
| ① | 영상과 소리에 대한 사용자 말이 모두 기록됨 | 한쪽이라도 미정 또는 감독 승계가 불완전 |
| 나머지 곡 | `selected`와 해당 경로의 고정 버전이 맞으며 곡 전체 무보정 예외는 사용자 동의가 있음 | 버전 불일치, 결과가 불확실한 Dispatch |
| ② | 피크 검사를 마친 전편을 사용자가 명시 승인 | 답이 모호함, 승인 뒤 소리 변경 |
| ③ | AAC 패킷·타이밍 일치, 곡마다 세 곳 이상 비교 | 불일치 |

중단하면 상태와 이유, 사용자가 고를 수 있는 다음 행동을 알린다. 방식을 대신 바꾸지 않는다.

## 2026-12-25 로컬 반영

실행 사본과 그래픽·인물 분리 코드를 포함한 제작실 식별, 첫 곡의 원본 변경 차단, 원 렌더 내용과 공개·승계 전후 대조, 복구 배정 사용 및 선택한 보정본의 처리 버전 고정을 적용했다. 구현 독립 판정은 수정 전 `defects_found`였다. 다섯 지적을 반영한 뒤 같은 범위의 독립 재검토는 진행하지 않았다.

승인된 2.2.0 후보를 전역에 설치했다. 이전 2.1.0의 아홉 파일은 `bb1f4f3`와 일치하고, 백업은 `~/.agents/backups/ensemble-flow.0xWZ6d/ensemble-flow`에 있다. 전역과 저장소는 설치 파일별 대조 및 `--identity`에서 일치했다. 다음 제작 시에는 당시의 값을 새로 읽는다. 실제 Run이나 배포를 시작하지 않았다.

## 8. 완료 기준

- [x] 참조 문서와 `SKILL.md`의 순서, 이름, 권한이 설계와 같다.
- [x] 두 저장소의 계약 이름, 명령, 파일 경로가 같다.
- [x] 활성 Run과 이전 승인본이 바뀌지 않았다.
- [x] 전역 설치본이 저장소와 같고 백업본이 남아 있다.
- [ ] 허가된 실제 제작에서 packet 확인과 내장 검사를 마쳤다.
- [ ] 사용자가 ①, ②, ③을 직접 보고 듣고 결정했다.

앞의 세 항목은 설계 반영 기준이다. 원음으로 끝난 작품의 승인과 B 출시 여부는 F2에 따로 기록한다. 실제 제작 결과와 설치 확인은 별도로 기록한다. 한 편에서 거치지 않은 모드와 실패 경로는 미확인으로 둔다.
