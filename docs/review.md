# From preview to approval

**English** · [한국어](review.ko.md) · [Ensemble Flow](../README.md)

You see the whole film first as a 720p preview. Nothing is rendered at 1080p before you approve it.

![Comments on the film change only those songs and lead to a new preview, an unclear answer is asked again, and approval starts the 1080p render and delivery.](figures/review.svg)

[Open diagram](figures/review.html) · [SVG](figures/review.svg)

## The audience watches once

When the first whole-film preview is ready, the model that did not direct watches it in a new session. It receives the film, its chapters and the credits, and does not open the director's concept or plans. Its report has two parts.

- **Defects:** anything broken, such as clipped words, a misspelled name, a covered face at a key moment or a picture out of sync
- **The three flattest places:** a bolder alternative for each, tied to the music there, and the passage that works best

There are no scores. The director fixes the defects and decides which suggestions to take. The audience does not return for a second round. From then on, you are the one who watches.

## Send comments

Say what you see. The coordinator passes your words to the director without summarizing them. The director changes only the songs concerned and you get a new preview with the next number. Earlier previews stay as they are, and there is no limit on rounds.

If it is unclear whether you approved, you are asked again. Approval is never recorded on a guess.

## What approval starts

**Approving the film includes permission to render it at 1080p.** Rendering starts at once without another question. It refuses to start if the songs, their order or their contents differ from the approved preview.

After rendering, three or more moments in every song are compared with the approved preview, including small type, cut-out edges and close views of faces.

| Result | What happens |
|---|---|
| They look the same | The master is delivered |
| A defect shows only at 1080p | That song is repaired and rendered again at 720p. The repaired moment and at least two others are compared with the approved preview. The reason and the times are recorded, and you are told at delivery |
| They look different, or it is hard to tell | You see a new preview and answer again |

## Delivery

`master.mp4` and `chapters.txt` are saved in `output/ensemble-flow/<run-id>/`. The chapter list starts at 00:00 and is ready to paste.

```text
00:00 Performance 01
06:19 Performance 02
11:31 Performance 03
```

You also hear how long each stage took and what was not verified. You decide whether the film is finished. Nothing is published.

[Next · Before sending anything again](recovery.md)
