# Follow one musical moment

**English** · [한국어](workflow.ko.md) · [Ensemble Flow](../README.md)

Follow one moment, a drum reply to a bass solo, to see which file holds what. All times are made up for this example.

## From the reply to the screen

1. **The coordinator divides the songs.** The second song, S002, starts ten minutes into `input/01.MP4`. `songs.json` records the source file with a zero-based start frame and an exclusive end frame.
2. **The ears note the moment.** The drums answer the bass 42 seconds into the song. `moments` in `music/S002.json` holds the time, the player and what is heard, and says whether it was heard or inferred.
3. **The director decides the picture.** At 42 seconds in `film/S002/plan.json`, a panel opens on the drummer. The map and the plan both count **seconds from the start of the song**, so the time carries over unchanged.
4. **The coordinator joins the film.** The first song lasts 6 minutes 19 seconds, so the moment lands at 07:01 in the film. `previews/p01/chapters.txt` lists when each song starts.

When you comment, use the time in the film. Say “the drummer appears too late at 07:01” and the director finds 42 seconds in S002.

## Commands and results

One production is called a Run. Its files are in `work/ensemble-flow/<run-id>/` in the video project. The coordinator runs these through `scripts/dispatch.sh`, checking each result before the next step. You do not need to run them.

| Command | What it starts | Files |
|---|---|---|
| `ingest` | Indexes the recordings first, only when you ask for it on a large shoot | `ingest.tsv` |
| `ears` | The ears listen to every song | `music/S001.json` |
| `trial first`, `trial second` | Two directors make the same song, one after the other | Two folders in `first-song/` |
| `trial publish` | Numbers the results so that the makers stay hidden | `first-song/1.mp4`, `2.mp4` |
| `trial choose 1` | Makes your choice the director and copies its work to the film folder | `director.txt`, `film/` |
| `director opus S001` | Makes the first song when a director is already chosen | `film/S001/` |
| `follow` | Sends your words or the audience report to the director | `packets/<key>.md` |
| `audience p01` | The audience watches the first whole-film preview | `review.md` |

Previews and the master are made with the video project's `workshop.py`. [From preview to approval](review.md) covers what follows.

## Choosing a director

![The trials run in sequence. If neither cut works, stop and discuss why.](figures/workflow.svg)

[Open diagram](figures/workflow.html) · [SVG](figures/workflow.svg)

Pick a song with a head (the main melody), several solos and a return to the head. With a director already chosen, use `director opus S001` or `director astra S001` with the actual ID. Show only that song and wait for the user before requesting the rest with [follow](dispatch.md).

Without a chosen director, the coordinator runs a blind comparison.

1. Write the song ID to `first-song/song.txt`. Start `trial first`. Only after a successful completion start `trial second`. Each director has one hour including rendering and works in a separate folder. The script draws the order once.
2. After both succeed, `trial publish` uses FFmpeg to copy the complete 720p renders with automatic metadata mapping disabled. Show only the randomly numbered `1.mp4` and `2.mp4` without hints. Nothing goes online.
3. If neither works, stop and discuss why. Otherwise run `trial choose 1` or `trial choose 2` according to the user's answer. Reveal the directors and [identify the chosen session](dispatch.md) before sending `follow`.

Record the user's exact words with the date in `style/DIRECTION.md`. Later directors can read what worked for this film without treating it as a rule.

[Previous · AI roles and model settings](models.md) · [Home](../README.md) · [Next · Where the two repositories meet](ensemble-me.md)
