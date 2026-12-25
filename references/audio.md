# Coordinator · First song and sound

Work in the video project. Below, `w` means `.venv/bin/python workshop/workshop.py`. Use the absolute Run path `$R` and substitute the actual song ID throughout. For every audio command require exit 0, JSON status `ready` and matching files and hashes. Stop on `blocked`, a nonzero exit or missing evidence. Do not improvise a replacement mode, install anything or start another session.

## Record the request

- `balanced` (B) is the candidate default for compatible new productions. It adds only a supported phrase's processing difference to the original. A doubtful passage may use C or stay untouched. Report each such change.
- `control` (C) limits the whole song to timing and band control of the original stereo recording, at most ±1 dB. Separated audio never enters the output.
- `studio` needs an explicit request. Only this mode can use a user-designated, authorized local reference. Use a project-relative path within the allowed area. Reject links, URLs and escapes. No reference means an in-house mix. Never find, download or insert reference audio.
- `original` preserves level, camera joins and short edge fades. No separation, mix, distribution gain, reference processing or X/Y preparation is needed when this is the offer.

Once the lineup and whole-song listening are complete, write the first song to the brief and create `R/audio/session.json`. Only the coordinator writes this file. Use one writer, a sibling temporary file and atomic replacement for each JSON update. Save past decisions and their reasons in the brief before replacing them.

```json
{"audioVersion":1,"firstSong":"S001","requested":"balanced","selected":null,"reference":null,"commonRevision":null}
```

The engine pins `firstSong` and `requested` in `audio/request.json`. Leave that file intact. Keep `requested` immutable. The offer defaults to it. Set `offeredMode` only while undecided and with explicit agreement to another mode. Preserve the quote and reason, and clear `reference` outside studio. Do not process a second song until the choice and director handoff are complete. Use `w audio status "$R"` to check the current state. Ready confirms the current stage only.

## Prepare an offer

For an enhanced offer run `w audio prepare "$R" --song S001`. Send the same ears a **follow** using a fresh key such as `S001-audio-r1`. This file is the entire packet. Substitute the project, Run, song, mode, exact user words, applicable range and the listening guidance below. Never include the private correspondence between anonymous files and their makers or modes.

```text
Ensemble audio 1
Scope: mix S001
Mode: balanced
Project: <absolute project>
R: <absolute Run>
Request: <verbatim words>
Range: <song frames, start inclusive and end exclusive>
Use the current map, roster, audio session, prepared original and stems for S001 only.
Read workshop/AUDIO.md for the current mix schema. Follow the listening guidance below.
Write only R/audio/S001/mix.json. Only the engine writes its outputs and cache.
Run .venv/bin/python workshop/workshop.py audio mix <absolute Run> --song S001
Listen to the original, internal comparison and proposed mix. Return the report path,
mixHash, heard ranges, findings and any unverified or held ranges through worker_done.
Keep the mode, source, level of the reference and performance timing intact.
No setup, network, external tools, changes to other songs or new sessions.
```

Include this hearing guidance in that packet.

1. Read `.agents/skills/mix-engineer/{SKILL.md,mix-presets.md}` and `.agents/skills/mastering-engineer/{SKILL.md,genre-presets.md}` solely for listening and QC. Bitwize Music Studio's [guidance](https://github.com/bitwize-music-studio/claude-ai-music-skills/tree/f43666fb5885981e3a6bda3f40c59d3295124cea) is CC0 1.0. Skip Suno, MCP calls, album state, model settings, automatic three-second fades and uniform −14 LUFS.
2. Check the source first. Listen to each suspect phrase in context and isolated, then recheck bleed, attack, room sound, dynamics, phase, mono, clipping, clicks and joins in the result. Keep overlapping voices or similar instruments grouped when unclear. Use `holds` for unsafe passages. No guesses from meters.
3. Use the engine's internal monitoring at equal loudness on the same passages. Only use files listed in the current `report.files`. Listen to `source.wav`, `candidate.wav` and, when present, `baseline.wav`, `reference.wav` or `self.wav`. Verify their recorded hashes. Compare original, one broad static stereo EQ within ±1 dB (or original when unnecessary) and the proposed mix. Follow lead and accompaniment separately. Offer one candidate only if one improves without damage to the other or new noise, and it beats both baselines. Prefer the internal studio mix on reference doubts. No reference match with any hold or unprocessed exception. Keep no test material.
4. Pick about 20 seconds each of quiet backing, a lead handoff and a loud ensemble where present. Supply the song-relative frame ranges in `mix.json`. Report the exact output hash and conclusions after listening. If you cannot hear, stop and report it.

Wait for a successful matching `worker_done` and verify the report and heard hash. Only then write `R/audio/S001/heard.json` with `{"mixHash":"<report.mixHash>","dispatch":"<successful Dispatch ID>","quote":"<actual listening notes>"}`. Preserve previous listening records in the brief. Bind each revision to its own listening result. If the first song changes after ① and the new `mixHash` differs from `decision.candidateHash`, include `revisionOf` with that selected candidate hash in the fresh hearing record. Do this again for every later enhanced song or changed mix. Missing evidence blocks the candidate. If there is no viable offer, ask about another attempt or original before making the picture. Leave `selected` null.

For either mode run `w audio compare "$R" --song S001` before directing. Original skips prepare, mixing and heard records. Compare freezes `audio/compare/r01/common.m4a` and `common.json` with the song bounds, fades and hashes. Record the returned revision as `commonRevision` in the session and brief, then check status. For enhanced offers confirm both WAVs and `key.json` in that revision. Only the coordinator opens this key and the picture order and publication records. If anonymity is compromised, stop and tell the user.

## Show the first song ①

Use one frozen soundtrack for both directors, with the same frame bounds and fades. Inspect their packets before sending. A known director renders a single cut. Run `w audio trial "$R" --song S001 --video "<actual 720p path>"` before presenting that cut and again before accepting it. Use the path printed by the latest render. For two directors put the ID in `first-song/song.txt`, launch the trials in order and wait for each to finish. `trial publish` checks the two latest renders, remuxes just one video and one audio stream from each, checks the anonymized pair and prints the files to show. Inspect the pictures for identifying text. Never send a folder.

For a recovered assignment use the matching `recovery-01/packet.md` and receipt. Stop if the original packet exists and differs. The workshop compares each original 720p render against its current picture inputs. Flow repeats that check around publication and copying and separately checks the numbered files. Keep both directors' materials unchanged through the choice. If a plan, graphic, look or render changed, reconcile it with the director before proceeding. Show and confirm a revised pair before using it.

> 첫 곡에서 영상과 소리를 따로 골라 주세요. 영상 1과 2는 소리가 같으니 화면만 비교해 주세요. X와 Y는 같은 구간의 음량을 맞춘 파일이고 영상 번호와 관계없습니다. “영상 1, 소리 Y”처럼 답해 주세요. 걸리는 곳이 있다면 그 부분도 알려 주세요.

Send the two numbered MP4s or ask for approval of the single cut, plus `X.wav` and `Y.wav` from the current comparison. Check each excerpt differs by at most 0.2 LU between sides. Without X/Y ask explicitly to keep the original. If the user answers only one question, record it and ask only the other. If neither picture works, pause without a handoff. Keep shown files intact. A revised picture uses the latest render and the next printed publication directory, with the same numbers. Require a choice of that actual pair. For audio-only revisions use a new comparison folder and keep the video `commonRevision` and prior letter mapping. Explain what changed.

## First-song decision

Record the date and exact words in the brief and `style/DIRECTION.md`. In the brief also record the actual picture path and approval, letter, selected mode, comparison revision and any exceptions. Save `selected` and the following `decision` together in the session. Check status again.

| Decision field | Value |
|---|---|
| `video` | Integer 1 or 2, or `"single"` |
| `quote` | Exact user words covering both choices |
| `revision`, `choice`, `candidateHash` | Actual comparison revision, X or Y and candidate hash from that key, **including when the user chose the original**. All three are null only for original without X/Y |
| `sourceHash` | Original hash from the matching key or the original-only common record |
| `exceptions` | Array, empty by default. For each agreed unprocessed range include `song`, `startFrame`, exclusive `endFrame`, and `quote` |

Resolve the letter privately to the actual mode. On `selected=original` leave earlier mixes, reports, comparison records and files in place as history. Use unfaded original PCM. Never request a new original mix or compare an inactive mix mode. Explain that the whole film may use different sound from the first video.

With enhancement selected, clarify mixed answers before recording them. Only unprocessed ranges can be exceptions. The whole-film gain still applies. For a whole song get consent for `[0, frames)` and keep the active mode. Do not substitute an entirely held song silently. For original, no enhancement exception is possible.

For two directors run the matching `trial choose 1` or `trial choose 2` only now. Confirm `first-song/choice.json`, `director.txt` and the chosen plan in `film/` before revealing the makers and continuing the winning session there. If interrupted before the choice record, reconcile the published files, decision and any partial film first. The same choice resumes only matching work. Never repeat a completed handoff. For a single director retain the existing film.

If the first song's source, parts or frozen fades change, `audio status` blocks further work. Keep the previous decision, common revision, user words and evidence in history. In one atomic session update set `selected`, `decision` and `commonRevision` to null before the next Dispatch. Recheck status. For source or timing changes refresh the map and whole-song listening. Prepare the new audio, compare again and record the new common revision before the same director renders a fresh 720p cut. Confirm picture and sound again at ①.

For a new audio direction alone, preserve the history, clear `selected` and `decision` and retain the existing video's `commonRevision`. Ask again only about the sound. Keep any revealed director and video number. Never redraw or choose again. For local changes within the selected direction show the result at ②. Changes to other songs require their own fresh evidence and ②. See [delivery](deliver.md).
