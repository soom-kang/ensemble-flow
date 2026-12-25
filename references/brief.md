# Coordinator · Prepare the Run

Write `R/brief.md` from the user's request. State facts and wishes. Do not add creative instructions of your own.

- **Request.** The user's words, unedited.
- **Players.** One line per person: an ID, the name and every instrument or vocal the user gave. IDs are P01, P02 and so on, for this film only. Keep supplied spelling and literal GUEST. Two people called GUEST get two IDs. Ask when a name or instrument is missing or ambiguous. Never copy a lineup from an earlier film. The user supplies it each time. Never add a person or change an instrument because of a face or a sound. The audience reads this list, so keep open questions out of it.
- **Material.** Source paths and any photos with their purpose.
- **Selection.** By default one chronological long-form film of every full take, without tuning, false starts and unrelated talk.
- **Exceptions.** Anything the user wants different from the project's defaults, and nothing else.
- **Lineup notes.** Who plays on which song, as far as the user said. For each `pending` song, the people in question and the source times that raise the question.

Names and instruments are all the user has to supply. Do not ask for a form, IDs, coordinates, standard instrument names, per-song lists or solo times.

Then prepare the files the workshop reads:

1. `R/songs.json`: one entry per performance in film order with `song` (S001 onward, separate takes included), `format`, `title`, `titleBasis`, `players`, `lineupStatus` and `parts` with `file`, `firstFrame` and `lastFrame` (exclusive, counted in source frames from zero). Every entry has `"format": 2`. A take that crosses two files has two parts. Leave room for the pickup, including a sung, unaccompanied or sustained opening, and let the last note decay.

   ```json
   [{"song": "S001", "format": 2, "title": "Autumn Leaves", "titleBasis": "given", "players": ["P01", "P02"], "lineupStatus": "confirmed",
     "parts": [{"file": "input/01.MP4", "firstFrame": 6288, "lastFrame": 29044}]}]
   ```

2. `R/players.json`: everyone in the film, keyed by ID.

   ```json
   {
     "P01": {"label": "PLAYER_A", "instruments": ["Vocal", "Guitar"], "x": [0, 620], "cut": [[20, 150, 560, 800]]},
     "P02": {"label": "GUEST", "instruments": ["Guitar"], "x": [760, 1200], "cut": []},
     "P03": {"label": "PLAYER_B", "instruments": ["Piano"], "visible": false}
   }
   ```

   - `label` and `instruments` are the user's exact words. Every later file refers to a sound by the ID and one of these strings, so never translate, shorten, refine or recase them.
   - `x` is the horizontal range and `cut` is a list of tight boxes `[x, y, width, height]` around the player and instrument, both in the 1920×1080 picture. Read them from source frames of this shoot. `still` needs an edit plan, so the director refines them later.
   - Use `"cut": []` for someone visible but too hard to separate and `"visible": false` for someone out of the picture.
3. `map prepare <R>`, then `map measure <R>`, for the listening clips, beats and hits. Let both finish before the ears start, because they write to the same music files.

   If a song's source or `parts` change later, bring it up to date in this order before going on:

   - Run both commands again with `--songs S001`. They rebuild the clips, `R/music/listen/index.json` and the measurements, move the old listening notes to `stale` and empty `listened`.
   - Send the song to the ears to hear in full. It is done when `listened` covers the new cut. Notes in `stale` are reference only and do not count. Never reuse their times.
   - If the song has a plan, have the director copy the new `parts` into it and re-time it.

   The workshop stops on a missing music map, a missing or empty `listened`, old measurements or mismatched `parts`. Check yourself that `listened` covers the whole new cut.

## Settle who plays on each song

Do this for each song before the ears hear it.

- `players` lists the IDs of everyone who plays or sings at any point in that song, including someone who joins midway or is out of the picture. Someone who only listens in the room is not on it.
- What the user said comes first. For the rest, compare the playing movements with the sound in the source. Sitting there or holding an instrument is not enough.
- Set `lineupStatus` to `confirmed` only when every participant is settled. If one is open, set `pending`, list only the people you are sure of and write the question in the lineup notes.
- A song is ready for the ears only when it is `confirmed` and `players` is present and non-empty. If a `confirmed` song has no ID list or an empty one, hold it and fix the entry yourself. The other ready songs proceed.
- Ask the user only when the source cannot settle it, and only about that song and those people. “On the second song, was the guitar A, B or both?”
- Not knowing who played one particular reply does not make a song pending. Confirm the lineup and leave the reply to the ears and director. Never ask the user to identify single notes.
- If a map, cue or credit names someone who is not on the song's list, hold that song and find out which one is wrong. Never add the person automatically. The one exception is a plan's `credits` with `"creditScope": "ensemble"`, which introduces the whole band and may list anyone in `players.json`. It applies to credits only, never to maps, cues or `follow`.

## Pin the production copy before creating a Run

For Ensemble Me use the approved account installation at `S="$HOME/.agents/skills/ensemble-flow"`. A checkout may be used only in projects that explicitly allow it. Set `S` once to that absolute path. Never switch copies during a Run.

Both copies can print `--identity` for comparison. For a project named `ensemble-me` in `pyproject.toml`, only the account copy may handle a Run. Use its output for the brief. The project digest covers the project manifest, lockfile, rules and workshop sources, including cutout tools, graphics modules, templates and font settings. Generated caches and recordings are outside this digest. Verify the actual Run inputs separately.

For a release candidate, first check active Runs and Dispatches. Wait for them to finish before replacing the account copy. With installation approval, run `bash scripts/install.sh` from the candidate checkout, save its backup path and compare `SKILL.md`, the complete `references/`, `scripts/dispatch.sh` and `scripts/handoff.py` to the installation with `cmp` and `diff -r`. Stop on any difference or missing approval. Preserve the installed candidate and restore the recorded backup if needed. Keep audio Runs on hold until their exact pair is available.

From the video project, check `Ensemble format 2` and `Ensemble audio 1` in `workshop/README.md`, and the latter in `.venv/bin/python workshop/workshop.py audio --help`. Run `bash "$S/scripts/dispatch.sh" --identity`. Stop on any failure. The account copy and video project are separate installations. Finish approved dependency and model setup **before** production. A candidate trial requires the user's agreement to that trial.

Before the first Dispatch, including optional ingest, copy the three output lines unchanged to `brief.md`. They give the standalone declaration `Ensemble audio 1` and the versions, paths and SHA-256 identities of Flow and Me. Keep these lines unique. Put the requested audio mode and any authorized reference in the brief. Preserve the Orca response in `run.json` unchanged. On resume compare the pinned lines with a fresh identity before any action. A mismatch stops work.

After every current song has been heard, record one line such as `First song: S001` and create `audio/session.json` following [the audio handoff](audio.md). If interrupted between these writes, reconcile them before sending another packet. Record the common revision and exact user decisions in the brief. Keep private comparison tables out of the shared brief.
