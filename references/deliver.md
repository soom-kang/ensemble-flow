# Coordinator · Previews, approval and delivery

**Whole-film preview.** Run `assemble <R>`. Only changed songs render. Send the user the path, the chapters, which songs changed and known limits, including passages where the players could not be told apart. Say that approving it starts the 1080p render at once.

**Changes.** Pass the user's words to the director unedited with `follow`. Fix only the affected songs, assemble the next preview and show it again. There is no limit on rounds. If it is unclear whether the user approved, ask.

**Approval.** Only the user can approve. Run `approve <R> pNN --quote '<their words>'`, then `assemble <R> --final`. Do not ask again about rendering at 1080p. The final render refuses to start if the songs, their order or their contents differ from the approved preview.

**Compare.** For every song, look at three or more matching moments in the final and the approved preview, including small type, mask edges and close views. For a defect that only 1080p reveals, fix that song, render it at 720p, compare the repaired moment and at least two others with the approved preview, and record it with `approve <R> --fix <song> --reason '...' --compared t1,t2,t3`. Tell the user at delivery. If it looks different, or you are unsure, show a new preview instead. A change to credits, who played what or the direction is never such a fix. It needs a new whole-film preview and approval.

**Deliver.** `output/ensemble-flow/<run-id>/master.mp4` and `chapters.txt` starting at 00:00. Report the time each stage took and anything unverified. The user decides whether it is finished. Never publish.
