# How Ensemble Flow works

**English** · [한국어](architecture.ko.md) · [Ensemble Flow](../README.md)

Open the video project in local Orca. The Codex session where you request the film is the coordinator. Each worker is a separate session that receives a Task and a Dispatch from Orca and follows only that assignment. A production request with `$ensemble-flow` or `/ensemble-flow` starts a Run. Asking how the skill works or reviewing its files leaves the project idle.

![Who decides, what Orca tracks and what code checks](figures/architecture.svg)

[Open diagram](figures/architecture.html) · [SVG](figures/architecture.svg)

## Who makes a decision?

Suppose you ask to see the drummer answer a bass solo. The coordinator copies your words into [the brief](../references/brief.md). The listener marks the reply in song time. The director might open a panel on the drummer or hold a wider shot. You judge the result in the preview.

The lineup comes from you. The coordinator records each name and instrument as you wrote it and confirms from the recording who took part in each song. It does not add people from an earlier film or guess them from a face or a tone. The listener names a player for a sound only with evidence, and the director can settle an open case from the picture.

| Component | Responsibility | Where to look |
|---|---|---|
| Installed skill | Tells the coordinator which sessions to start and when to wait for you | [SKILL.md](../SKILL.md) and [role instructions](../references/) |
| Coordinator | Prepares the files, requests work, checks completion and asks for your decisions | `run.json`, `brief.md`, `dispatch/` in the Run folder |
| Local Orca | Tracks the production (Run), each assignment (Task) and its individual attempts (Dispatch) | Orca Task and worker records |
| Video project | Supplies recordings, creative direction and the tools to render, assemble and record approval | [Ensemble Me](ensemble-me.md), `workshop/`, `style/` |

For [mixing and mastering](ensemble-me.md#mixing-and-mastering), the ears prepare and listen to each mix. The coordinator keeps the identities behind the picture numbers and sound letters private. You choose picture and sound separately for the first song and approve them together on the full 720p film.

## Which checks run in code?

[dispatch.sh](../scripts/dispatch.sh) builds a packet of instructions and paths. It checks the Run path and reserves a folder for each attempt. Orca starts workers in the current worktree. A packet limits what a worker should read or write by instruction. Workers share the project filesystem.

The coordinator must wait for successful completion, protect the blind comparison and ask for your answer at each review. The script cannot tell whether you have answered. The project’s Workshop checks the recorded approval against the film before rendering the master. In a film that uses Ensemble format 2, it also stops at a song with an unconfirmed lineup or a player ID that does not belong there. It cannot tell whether the right person was named for a sound. Only you can decide whether the film is finished.

[Home](../README.md) · [Next · Start in the video project](setup.md)
