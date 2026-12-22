# Who checks the revision?

> **This guide describes v1.1.3.** Version 2.0 has new roles and a new flow. See [SKILL.md](../SKILL.md). The guides and diagrams will be updated separately.

[English](review.md) · [한국어](review.ko.md) · [Ensemble Flow](../README.md)

Both reviewers see the same locked first cut. For later cuts, the effect of the change determines who returns.

![C routes changes by impact. Both reviewers return when the impact is uncertain.](figures/review.svg)

[Open diagram](figures/review.html) · [SVG](figures/review.svg)

## What reviewers can see

C locks v01 before sending the pair once. D and E use fresh sessions and choose their own samples from `review.md`, `candidate.mp4`, `chapters.txt` and `frames/`. They share a workspace. Instructions limit access to the selected materials. Keep the timeline, proposals, attempts and other reports private.

C includes every cue, transition and long hold in the inline inventory. Identify split entries by cue ID and start, and leave final times blank for omitted cues. Each reviewer writes up to five observations with final time, evidence, impact and a recommendation. They identify unheard or unseen ranges.

## A hand disappears behind a caption

C moves the caption and checks the picture. Even if the timeline stays fixed, E revisits the affected passage and adjacent cuts. If the move also delays a joke, D returns too. Use both when unsure. A typo can skip both only if meaning, length and layout are unchanged. Disclose any skipped review.

Keep earlier versions intact. Use restricted follow-ups for v02 and v03. Finish requested reviews at v03 and stop. A serious sync error or other unresolved serious defect blocks the master. Give the candidate path and explain the blocker.

## Delivery

Copy one selected candidate and its chapter list to a fresh `output/ensemble-flow/<run-id>/`. The master keeps original sound. Start the list at 00:00 and give a separate opening its own line.

```text
00:00 Opening
00:18 Performance 01
06:42 Performance 02
```

Use temporary titles for unknown songs. If three sections of at least ten seconds would require invented divisions, supply timestamps and explain the limitation. Report the selected cut, changes and unreviewed passages. The user watches the result and decides whether to accept it. Nothing is published.

[Next · Before sending anything again](recovery.md)
