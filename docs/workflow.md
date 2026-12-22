# Follow one musical moment

**English** · [한국어](workflow.ko.md) · [Ensemble Flow](../README.md)

Follow one moment, a drum reply to a bass solo, to see which file holds what. All times are made up for this example.

![A moment at 10:42 in the recording is at 42 seconds in the music map and the plan, and at 07:01 in the film.](figures/workflow.svg)

[Open diagram](figures/workflow.html) · [SVG](figures/workflow.svg)

## From the reply to the screen

1. **The coordinator divides the songs.** The second song, S002, starts ten minutes into `input/01.MP4`. `songs.json` records the source file with its first and last frame.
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
| `trial choose 1` | Makes your choice the director and moves its work to the film folder | `director.txt`, `film/` |
| `director opus S001` | Makes the first song when a director is already chosen | `film/S001/` |
| `follow` | Sends your words or the audience report to the director | `packets/<key>.md` |
| `audience p01` | The audience watches the first whole-film preview | `review.md` |

Previews and the master are made with the video project's `workshop.py`. [From preview to approval](review.md) covers what follows.

## Choosing a director

In a project without a director, two directors make the same song for one hour each, including rendering. Neither opens the other's folder, and order and numbering are random. The coordinator does not say who made which until you choose.

If you like neither, no other song is made until you have looked for the reason together. After your choice, your words go into the project's `style/DIRECTION.md` with the date. They are notes about that film and do not become rules for the next one.

[Next · From preview to approval](review.md)
