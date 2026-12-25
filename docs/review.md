# From preview to approval

**English** · [한국어](review.ko.md) · [Ensemble Flow](../README.md)

You see the whole film first as a 720p preview. Nothing is rendered at 1080p before you approve it.

![Approval starts the 1080p render. Compare at least three moments per song before delivery.](figures/review.svg)

[Open diagram](figures/review.html) · [SVG](figures/review.svg)

## The audience watches once

When the first whole-film preview is ready, the model that did not direct watches it in a new session. It receives the film, its chapters and the credits, and does not open the director's concept or plans. Its report has two parts.

- **Defects:** anything broken, such as clipped words, a misspelled name, a covered face at a key moment or a picture out of sync
- **The three flattest places:** a bolder alternative for each, tied to the music there, and the passage that works best

There are no scores. The director fixes the defects and decides which suggestions to take. The audience does not return for a second round. From then on, you are the one who watches.

The [audience](../references/audience.md) samples contact sheets and consecutive frames across the film, compares them with the music where audible and reports blind spots. After revisions the coordinator assembles again and shares the preview path, chapters, changed songs and known limits.

## Send comments

Say what you see or hear and when. The coordinator sends your exact words to the director for picture changes and to the ears for sound changes. Only the affected songs are revised before you get a new numbered preview. Earlier previews stay as they are, and there is no limit on rounds.

If it is unclear whether you approved, you are asked again. Approval is never recorded on a guess.

## What approval starts

Approve the **picture and sound together**. Ears listens to changes and joins first. The master copies the approved AAC and checks packet contents and timing. Any sound change requires a new preview and approval.

**Approving the film includes permission to render it at 1080p.** Rendering starts at once without another question. It refuses to start if the songs, their order or their contents differ from the approved preview.

After rendering, three or more moments in every song are compared with the approved preview, including small type, cut-out edges and close views of faces.

| Result | What happens |
|---|---|
| They look the same | The master is delivered |
| A defect shows only at 1080p | Follow the repair steps below before delivery |
| They look different, or it is hard to tell | You see a new preview and answer again |

## How the coordinator records approval

Only after your explicit approval, the coordinator sets `R` to the Run folder, `preview` to the approved version (for example `p02`) and `quote` to your exact words. Run from the project root.

```sh
.venv/bin/python workshop/workshop.py approve "$R" "$preview" --quote "$quote" &&
.venv/bin/python workshop/workshop.py assemble "$R" --final
```

The Workshop records the preview inputs in `approval.json`. It checks for a nonempty quote. The coordinator must verify consent.

## Repair a defect visible only at 1080p

1. Have the director fix only the affected song and render it again at 720p.
2. Compare the new 720p render with the approved preview at the repaired moment and at least two other points in the song.
3. If the picture looks different or you are unsure, stop. Show a new whole-film preview and get fresh approval before rendering at 1080p again.
4. Keep direction, credits, boundaries, frame counts, sync, `approval.json.audio` and all audio inputs unchanged. Only if the pictures match, [record the repair](../references/deliver.md) and reassemble the master. Substitute the actual song ID, reason and comparison times in seconds from the song's start.

   ```sh
   .venv/bin/python workshop/workshop.py approve "$R" --fix S002 --reason "$reason" --compared 12.4,42,80.1 &&
   .venv/bin/python workshop/workshop.py assemble "$R" --final
   ```

5. Check the repair in the new master and compare at least three moments per song with the approved preview again. Apply the same decision table before delivery.
6. At delivery, tell the user what changed, why and which moments you compared.

## Delivery

`master.mp4` and `chapters.txt` are saved in `output/ensemble-flow/<run-id>/`. A new master uses a new `rNN/` subdirectory. Use the actual printed paths. The chapter list starts at 00:00 and is ready to paste.

```text
00:00 Performance 01
06:19 Performance 02
11:31 Performance 03
```

You also hear how long each stage took and what was not verified. You decide whether the film is finished. Nothing is published.

[Previous · Orca assignments and follow-ups](dispatch.md) · [Home](../README.md) · [Next · Before sending anything again](recovery.md)
