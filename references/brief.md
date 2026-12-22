# Coordinator · Prepare the Run

Write `R/brief.md` from the user's request. State facts and wishes. Do not add creative instructions of your own.

- **Request.** The user's words, unedited.
- **Players.** Instrument and exact credit for each. Keep supplied spelling and literal GUEST. Ask when a pair is missing or ambiguous. Never copy a lineup from an earlier film unless the user says so.
- **Material.** Source paths and any photos with their purpose.
- **Selection.** By default one chronological long-form film of every full take, without tuning, false starts and unrelated talk.
- **Exceptions.** Anything the user wants different from the project's defaults, and nothing else.

Then prepare the files the workshop reads:

1. `R/songs.json`: one entry per performance in film order with `song` (S001 onward, separate takes included), `title`, `titleBasis` and `parts` with `file`, `firstFrame` and `lastFrame` (exclusive, counted in source frames from zero). A take that crosses two files has two parts. Leave room for the pickup and let the last note decay.
2. `R/players.json`: for each player `x` as the horizontal range in the 1920×1080 picture and `cut` as tight boxes `[x, y, width, height]` around the player and instrument. Check them with `still`.
3. `map prepare <R>` and `map measure <R>` for the listening clips, beats and hits. These two can run while you do something else.
