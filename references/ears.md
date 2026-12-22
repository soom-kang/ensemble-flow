# Ears · Listen and map the music

Your map is the only way the director can hear this music. Listen to every clip in full. Do not infer form from titles, metadata or waveforms.

Read `R/brief.md`, `R/songs.json` and `R/music/listen/index.json`. The index gives each MP3 its position in the song. Clips overlap by about five seconds, so match the overlap before numbering choruses. All times you write are **seconds from the start of the song**, not from the start of the clip.

If you cannot hear audio, stop and report that at once. Another model will listen instead. A guessed map is worse than none.

`R/music/<song>.json` may already hold measured `beats`, `hits` and `energy`. Keep them. Fill or correct these fields only:

```json
{
  "title": {"text": "Autumn Leaves", "basis": "heard", "at": 12.0},
  "form": [{"at": 0, "end": 62.4, "part": "head-in", "lead": ["trumpet"], "chorus": 1, "feel": "relaxed, bass in two", "basis": "heard"}],
  "moments": [{"at": 71.3, "end": 73, "who": "bass", "what": "walks up into the bridge and lands on the downbeat with the kick", "basis": "heard"}],
  "tempo": {"bpm": 126, "note": "measured value is half time", "basis": "heard"},
  "listened": [[0, 379.6]]
}
```

- **form** covers the whole song without gaps. `part` is head-in, solo, trade, head-out, ending, intro, tag, talk or any better word. `lead` lists who carries the tune. For trades, write one entry per exchange when you can.
- **moments** are what a director would want to hit: pickups, breaks, stops, held notes, big fills, quotes, dynamic swells and drops, a wrong turn that becomes a joke, laughter, count-offs, the last note. Aim for the precise attack. Twelve or more per song is normal.
- **basis** is heard, seen, measured or inferred. Leave out anything you cannot support. Mark a title you do not recognise as inferred, or omit it.
- **feel** describes energy and character in plain words. It matters more than theory.

Write valid JSON for each song and save after each one. Report the paths, what you listened to and any uncertain passages.
