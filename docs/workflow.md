# Follow one musical moment

**English** · [한국어](workflow.ko.md) · [Ensemble Flow](../README.md)

Follow one moment, a drum reply to a bass solo, to see which file holds what. All times are made up for this example.

## From the reply to the screen

1. **The coordinator divides the songs.** The second song, S002, starts ten minutes into `input/01.MP4`. `songs.json` records the source file with a zero-based start frame and an exclusive end frame, and lists everyone who took part in the song. If someone's part is still unclear, this song waits while the others go on.
2. **The ears note the moment.** The drums answer the bass 42 seconds into the song. `moments` in `music/S002.json` gives the moment its own ID and holds the time, the player and what is heard, and says whether it was heard or inferred.
3. **The director decides the picture.** At 42 seconds in `film/S002/plan.json`, a panel opens on the drummer. The shot can follow only the drummer's confirmed sounds or the whole band. The map and the plan both count **seconds from the start of the song**, so the time carries over unchanged.
4. **The coordinator joins the film.** The first song lasts 6 minutes 19 seconds, so the moment lands at 07:01 in the film. `previews/p01/chapters.txt` lists when each song starts.

When you comment, use the time in the film. Say “the drummer appears too late at 07:01” and the director finds 42 seconds in S002.

## When two people play the same instrument

Now suppose PLAYER_A sings and plays guitar, and PLAYER_B also plays guitar. At 42 seconds the voice holds a note and one guitar answers. The ears write two moments, one for the voice and one for the guitar. If they cannot tell whose guitar it was, both players stay as candidates.

The director then looks at the hands. If PLAYER_B is clearly playing the reply, `cues` in `plan.json` points to that one moment and names PLAYER_B. The voice is untouched and the music map stays as the ears wrote it. If the picture does not settle it either, the film names nobody and can show both guitarists together. You are not asked to identify single notes.

## Commands and results

One production is called a Run. Its files are in `work/ensemble-flow/<run-id>/` in the video project. The coordinator runs these through `scripts/dispatch.sh`, checking each result before the next step. You do not need to run them.

| Command | What it starts | Files |
|---|---|---|
| `ingest` | Indexes the recordings first, only when you ask for it on a large shoot | `ingest.tsv` |
| `ears` | The ears listen only to songs whose lineup is settled, and to the rest later | `music/S001.json` |
| `follow` · `Scope: mix S001` | For enhancement the same ears mix and listen to one song | `audio/S001/mix.json`, `audio/S001/report.json` |
| `trial first`, `trial second` | Two directors make the same song, one after the other | Two folders in `first-song/` |
| `trial publish` | Numbers the results so that the makers stay hidden | `first-song/1.mp4`, `2.mp4` |
| `trial choose 1` | Makes your choice the director and copies its work to the film folder | `director.txt`, `film/` |
| `director opus S001` | Makes the first song when a director is already chosen | `film/S001/` |
| `follow` · `Scope: film` | Routes whole-film picture notes to the director and sound notes to the ears | `packets/<key>.md` |
| `audience p01` | The audience watches the first whole-film preview | `review.md` |

Use the video project's `workshop/workshop.py` for `audio prepare` before mixing, `audio compare` before first-song direction and assembly of previews and the master. See [mixing and mastering](ensemble-me.md#mixing-and-mastering) for the original and enhanced paths. [From preview to approval](review.md) covers what follows.

## Choosing a director

![The trials run in sequence. If neither cut works, stop and discuss why.](figures/workflow.svg)

[Open diagram](figures/workflow.html) · [SVG](figures/workflow.svg)

After every song has been heard, pick the one that best shows this lineup and how its music changes. A song with a head (the main melody), several solos and a return to the head is one example. Before either director starts, follow [the audio handoff](../references/audio.md) to freeze the common soundtrack. With a director already chosen, use `director opus S001` or `director astra S001` with the actual ID. Verify the printed path with `audio trial`. Ask separately about the cut and X/Y, or confirm the original. If the user hasn’t approved it, ask for feedback and wait. Request the remaining songs with [follow](dispatch.md) only after approval.

If no director has been chosen, Opus and Astra each make a cut. The coordinator hides their identities until the user chooses.

1. Write the song ID to `first-song/song.txt`. Start `trial first`. Only after a successful completion start `trial second`. The script draws the order once. Each director works separately for up to one hour including rendering. `trial first` is a command. `dispatch/trial-first/` holds its request records. The cuts go in `first-song/a/` and `first-song/b/`.
2. After both succeed, `trial publish` uses FFmpeg to copy the complete 720p renders with automatic metadata mapping disabled. The script draws the numbers independently of the work order. The script checks both soundtracks before and after copying. Show the printed `1.mp4` and `2.mp4` without hints. A revised pair keeps its numbers in a new `rNN/` directory. Offer X/Y separately or confirm the original. Nothing goes online.
3. If neither works, stop and discuss why. Once both choices are recorded, run `trial choose 1` or `trial choose 2` according to the user's answer. Reveal the directors and [identify the chosen session](dispatch.md) before sending `follow`.

Record the user's exact words with the date in `style/DIRECTION.md`. Later directors can read what worked for this film without treating it as a rule.

[Previous · AI roles and model settings](models.md) · [Home](../README.md) · [Next · Where the two repositories meet](ensemble-me.md)
