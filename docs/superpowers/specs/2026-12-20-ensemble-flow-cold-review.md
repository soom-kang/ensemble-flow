# ensemble-flow skills 독립 콜드 리뷰

2026-12-20 · 대상: `/Users/soom.kang/Desktop/work/2.services/ensemble-flow/` (구현된 Skill, 파일 11개) · 절차: sharpen-cold-review

**판정: `gaps_present`**

정상 흐름(분석 → 연출 → 편집 → 리뷰 → 출력)은 파일들만 보고도 끝까지 따라갈 수 있다. 하지만 실패 복구, 연출안 통합 규칙, 리뷰 후 수정 루프에서는 실행하는 에이전트가 추측해야 한다.

이 문서는 리뷰 결과 기록이다. 반영 여부는 사용자가 확인한 뒤 정한다.

## 리뷰 방식

- **독립성:** 요청한 세션은 앞서 설계 리뷰(`2026-12-20-ensemble-flow-review.md`)를 쓴 맥락이 있어 독립 리뷰어가 될 수 없다. 그래서 대화 맥락이 전혀 없는 새 subagent를 띄웠다.
- **리뷰어에게 준 것:** 파일 11개, 리뷰할 질문, 읽어도 되는 범위만 줬다. 이전 설계 리뷰, 설계 문서, 요청 세션의 의견은 주지 않았다.
- **모드:** comprehension. 질문은 "Skill을 실행하는 coordinator와 각 worker가 이 파일들만으로 자기 역할을 끝낼 수 있는가"였다.
- **읽은 범위:** 아래 11개 파일을 모두 끝까지 읽었다. 명령 실행과 파일 수정은 없었다.

  | 파일 | 줄 수 |
  |---|---|
  | SKILL.md | 27 |
  | dispatch.sh | 66 |
  | prompts/brief.md | 16 |
  | prompts/ingest.md | 1 |
  | prompts/analysis.md | 6 |
  | prompts/opus.md | 1 |
  | prompts/astra.md | 1 |
  | prompts/edit.md | 11 |
  | prompts/creative.md | 1 |
  | prompts/editorial.md | 1 |
  | prompts/finish.md | 5 |

- **인용 대조:** F1, F2, F6이 인용한 줄은 요청 세션이 원문과 맞춰 봤고 일치했다. 이는 인용이 정확한지만 본 것이고, 결론을 다시 판단한 것은 아니다.

## 리뷰어가 정리한 실행 흐름

| 단계 | 실행 주체 | 명령 / 설정 | 출력 |
|---|---|---|---|
| 0. Run 생성 | C | `orca orchestration run-create --environment local --objective 'ensemble-flow jazz edit' --json` (SKILL.md:12) | `R/run.json`, `R/brief.md` |
| 1. ingest (선택) | H | `bash "$S/dispatch.sh" "$R" ingest` · antigravity gemini-helium medium | `R/ingest.tsv` (sourceId, path, inMs, outMs, tag, confidence) |
| 2. analysis | A | `bash "$S/dispatch.sh" "$R" analysis` · antigravity gemini-4-neon high | `R/analysis/index.md`, `references.md`, `<songId>.tsv` |
| 3. direction | B ∥ C | `bash "$S/dispatch.sh" "$R" direction` · claude claude-opus-5-5 xhigh. C는 prompts/astra.md를 직접 수행 | `R/direction/opus.md`, `R/direction/astra.md` |
| 4. 통합·편집 | C | 렌더 전 B에 `bash "$S/dispatch.sh" "$R" follow "<dispatch-id>" "<absolute-packet-path>"` | `R/direction/edit.tsv`, `R/direction/objections.md`, `R/cut/v01/{candidate.mp4, timeline.tsv, chapters.txt, review.md}` |
| 5. review | D ∥ E | `bash "$S/dispatch.sh" "$R" review v01` (SKILL.md:21에서 추론) · D: claude claude-opus-5-5 high, E: codex gpt-6.3-astra high | `R/review/v01/creative.md`, `R/review/v01/editorial.md` |
| 6. finish | C | 수정할 때만 v02, v03 (최대 2회) | `output/ensemble-flow/<run-id>/` |

**완료·실패 신호**
- `worker-start` 영수증은 시작했다는 뜻일 뿐이다. 결과는 성공한 `worker_done` 뒤에만 쓴다 (SKILL.md:16).
- dispatch.sh는 `"<role> exit <status>"`를 출력한다. 0이 아니면 worker-start 자체가 실패한 것이다.
- 응답이 사라지면 `orca orchestration worker-list --environment local`로 확인한다.
- 확정된 실패는 `--task`와 `--retry-of`로 한 번만 복구한다 (SKILL.md:27).

## Findings (영향이 큰 순서)

**F1 [High] 문서에 적힌 복구 절차를 dispatch.sh로는 실행할 수 없음**
- 위치: SKILL.md:27, dispatch.sh:30
- 사실: SKILL.md는 "기존 --task와 --retry-of를 함께 사용해 한 번 복구"하라고 한다. dispatch.sh에는 이 인자를 넘길 자리가 없다. `launch()`가 `mkdir "$dir" || return 1`로 `R/dispatch/<role>`을 만들기 때문에, 같은 phase를 다시 부르면 바로 실패한다. review phase는 creative와 editorial 둘 다 실패한다.
- 결과(추론): 복구할 때 C가 worker-start 명령을 직접 조립해야 한다. 플래그, spec 파일(기존 packet.md 재사용 여부), 영수증 저장 위치를 모두 추측해야 한다. 리뷰 한쪽만 다시 시작하는 방법도 정해져 있지 않다.

**F2 [Medium] edit.md의 통합 규칙이 안에서 충돌함**
- 위치: prompts/edit.md:1
- 사실: "콘셉트 하나를 고른다 … 다른 안에서는 어울리는 cue만 빌린다" 바로 뒤에 "B의 장면·서사·진입 시점과 C의 크롭·모션·세부 타이밍을 우선한다"가 온다.
- 결과(추론): C의 안을 골랐을 때도 장면과 서사는 B를 우선해야 하는지 알 수 없다. 실행할 때마다 통합 방식이 달라질 수 있다.

**F3 [Medium] astra.md가 요구하는 내용과 출력 형식이 맞지 않음**
- 위치: prompts/astra.md:1
- 사실: 본문은 "구도, 모션, 프레이즈 안에서의 타이밍과 구현 방법을 제안"하라고 한다. 그런데 표 형식은 "(cueId, 보여줄 것, 음악적 이유, 강도 1~3)"로 opus.md와 똑같고, crop·motion·timing 열이 없다.
- 결과(추론): edit.md가 우선하라는 "C의 크롭·모션·세부 타이밍"을 담을 정해진 자리가 없다.

**F4 [Medium] 리뷰 후 수정 루프의 후반부가 정의되지 않음**
- 위치: prompts/finish.md:1, 3
- 사실:
  - finish.md는 `R/review/v01/{creative,editorial}.md`라는 고정 경로만 읽는다.
  - v02 follow 결과는 "요청한 결과를 기다린다"로 끝난다. 그 결과를 다시 finish 규칙으로 처리하는지, 두 번째 수정의 기준이 무엇인지 없다.
  - "해당 리뷰어"가 지적한 사람인지, 바뀐 범위와 관련된 역할인지도 정의돼 있지 않다.
  - 시간축이 바뀌지 않은 수정이면 `R/review/v02`가 빈 폴더로 남는데, 그때 v02를 그대로 최종으로 써도 되는지도 없다.
- 결과(추론): 최종본을 고르는 기준과 루프를 끝내는 기준을 추측해야 한다.

**F5 [Medium] follow packet의 저장 위치와 dispatch ID를 찾는 법이 없음**
- 위치: SKILL.md:25, prompts/edit.md:4, dispatch.sh:16-18
- 사실: dispatch.sh는 4번째 인자로 받은 packet 파일을 복사만 한다. C가 그 packet을 어디에 먼저 쓰는지는 정해져 있지 않다(SKILL.md:10에는 "스킬 폴더에는 실행 자료를 쓰지 않는다"는 금지만 있음). `<dispatch-id>`를 `R/dispatch/opus/receipt.json` 같은 영수증에서 찾으라는 안내도 없다. SKILL.md:25는 "R/dispatch에 개별 보관"하라고 하지만 파일 이름이 없다.
- 결과: 위치와 이름이 그때그때 정해진다. 재개할 때 다른 세션이 찾기 어렵다(추론).

**F6 [Low-Medium] SKILL.md의 역할 문자 표기가 다른 파일과 어긋남**
- 위치: SKILL.md:8
- 사실: "C가 조율·연출 B·제작을 겸한다"고 되어 있지만, SKILL.md:20과 opus.md:1에서 B는 Opus 연출 worker다. C의 연출 파일은 astra.md다.
- 결과(추론): coordinator가 자기가 B 역할도 맡는 것으로 오해할 수 있다. "연출 한 안"을 잘못 쓴 것으로 보인다.

**F7 [Low-Medium] 리뷰어가 볼 프레임 시트의 위치가 정해지지 않음**
- 위치: prompts/edit.md:11, prompts/creative.md:1, prompts/editorial.md:1
- 사실: review.md에 "공용 프레임 시트 경로"를 적으라고 하지만 파일 이름과 위치가 없다. 리뷰어는 "packet의 Cut 안에서 review.md, candidate.mp4, chapters.txt와 명시된 자료만" 읽는다.
- 결과(추론): 시트가 Cut 폴더 밖에 있으면 리뷰어는 읽어도 되는지 판단해야 한다.

**F8 [Low] 재개할 때 기존 R을 찾는 방법이 없음**
- 위치: SKILL.md:12, 27
- 사실: "재개 시 기존 R과 Orca Task를 이어간다"고만 적혀 있다. 사용자에게 run-id를 받는지, `work/ensemble-flow/`를 훑는지 없다.
- 결과: Run이 여러 개면 C가 추측하거나 사용자에게 물어야 한다.

**F9 [Low] 캐시 일치 기준이 파일마다 다름**
- 위치: SKILL.md:18, prompts/analysis.md:5
- 사실: SKILL.md는 "ID·경로·크기·수정시각과 분석 목적", analysis.md는 "ID·파일 버전·분석 목적"이라고 한다. 캐시 파일의 형식과 "분석 목적"을 적는 방법은 정의돼 있지 않다.
- 결과: 캐시를 재사용할지가 실행마다 다르게 판정될 수 있다.

**F10 [Low] "LAX" 지시가 두 파일에서 다르게 읽힘**
- 위치: prompts/edit.md:6, prompts/brief.md:9
- 사실: brief.md는 LAX 5를 레퍼런스로 지정한다("리듬에 따라 늘고 줄어드는 활자"). edit.md는 "LAX 기본 연출은 가져오지 않는다"고 한다.
- 결과(추론): 기존 파이프라인의 기본값만 막는 것인지, LAX 기법 자체를 피하라는 것인지 구분하기 어렵다.

**F11 [Low] 모델 ID 표기 방식이 섞여 있음**
- 위치: dispatch.sh:51-53
- 사실: `gemini-helium`에는 버전이 없고 `gemini-4-neon`에는 있다. SKILL.md는 "Helium", "Neon", "Opus"로만 부른다. 실제 ID가 유효한지는 판단 범위 밖이다.

**F12 [Low] 데이터 형식의 세부가 빠져 있음**
- 위치: prompts/ingest.md:1, prompts/analysis.md:6, prompts/edit.md:9
- 사실: ingest의 tag 값은 `nonperformance` 하나만 정의돼 있고 confidence 척도가 없다. `<songId>`를 만드는 규칙과 index.md와의 연결이 없다. 잘린 cue를 나눌 때 ID 규칙(같은 cueId 반복인지, 접미사인지)이 없다.
- 결과: 다음 단계가 이해할 수는 있지만, 형식이 실행마다 달라질 수 있다.

## 문제없다고 확인된 부분

- phase와 prompt의 대응: ingest→ingest.md, analysis→analysis.md, direction→opus.md, review→creative.md·editorial.md
- packet 헤더의 Cut·Report 경로가 finish.md의 `R/review/v01/{creative,editorial}.md`와 맞음
- review.md의 핵심 cue 표(형식, 리드, 반응)가 분석 TSV의 form, lead, response 열과 맞음
- "한쪽이 실패해도 다른 쪽을 재시작하지 않는다"는 규칙이 SKILL.md와 dispatch.sh(wait 두 번)에서 일치
- "B나 리뷰 한쪽 생략은 사용자 동의가 있을 때만"이라는 규칙이 SKILL.md와 edit.md에서 일치

## 한계

- 이번 리뷰는 문서가 스스로 이해되는지만 봤다.
- Orca CLI 플래그, 모델 ID, agent 이름이 실제로 지원되는지, follow가 이미 끝난 worker에게 도달하는지, 영수증의 필드 이름은 범위 밖이었다. (모델 ID와 effort는 설계 리뷰 때 `orca agent models`로 확인한 바 있다.)
- edit.md가 언급하는 `work/pipeline/{beats,motion,render,assemble}.py`와 `work/remotion/`이 실제로 있는지는 확인하지 않았다.
- 창의적 품질과 모델 선택은 이번 범위에 포함되지 않았다.
- 실행해서 검증한 것은 없다.

Next: sharpen-challenge — dispatch.sh로 F1의 실패 복구 경로를 실제로 실행할 수 있는가?
