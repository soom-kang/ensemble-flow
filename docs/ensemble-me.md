# Where the two repositories meet

**English** · [한국어](ensemble-me.ko.md) · [Ensemble Flow](../README.md)

Ensemble Flow decides the roles, their order and when you are asked. [Ensemble Me](https://github.com/soom-kang/ensemble-me) holds the direction, the production tools and the recordings. Open Ensemble Me in Orca to make a film.

![The workshop prepares clips and measurements. The ears write a music map. The director uses the drum reply at 42 seconds in S002 to plan and render the 720p song.](figures/ensemble-me.svg)

[Open diagram](figures/ensemble-me.html) · [SVG](figures/ensemble-me.svg)

## Set up a Mac

Ensemble Me's [setup guide](https://github.com/soom-kang/ensemble-me#set-up-a-mac) lists the tools you need. With those ready, run this where you keep projects.

```sh
git clone https://github.com/soom-kang/ensemble-me.git
cd ensemble-me
uv sync --locked
npm --prefix remotion ci
mkdir -p input references
```

These commands prepare the workshop. If you still need the global skill, [install it separately](setup.md#install-the-skill).

## What the project must provide

The coordinator checks for these files at the start. If one is missing, it says which and stops. Another video project works too, as long as it provides them.

| File | Purpose | Read by |
|---|---|---|
| `AGENTS.md` | Fixed rules that cannot be changed | Coordinator, director |
| `style/DIRECTION.md` | What the user wants and what they have said | Director |
| `style/VISUAL_QA.md` | What the audience reports | Audience |
| `workshop/workshop.py` | Stills, renders, assembly and the approval record | Coordinator, director |

`workshop.py` must provide the commands `still`, `render`, `map`, `assemble` and `approve`. Their use is described in [Ensemble Me's workshop guide](https://github.com/soom-kang/ensemble-me/blob/main/workshop/README.md) (Korean).

## Inside a Run

The coordinator saves the local Orca Run response in `work/ensemble-flow/<run-id>/run.json`. All paths below start in that Run folder.

In the [drum reply example](workflow.md), the drums answer the bass 42 seconds into the second song, `S002`. Both the music map and the edit plan use 42 seconds because both count from the start of the song.

| Stage | Files and commands |
|---|---|
| Prepare | The [brief instructions](../references/brief.md) explain how `brief.md` preserves your words and exact credits, including GUEST. Resolve ambiguous names first. In `songs.json`, use one entry per take and one part per source span. `players.json` holds horizontal ranges and cutout boxes in 1920×1080 coordinates. |
| Listen | `map prepare` creates MP3 clips and `music/listen/index.json`. `map measure` supplies beats, hits and energy. The listener retains them and adds form and moments to `music/S002.json`. |
| Direct | `film/concept.md` describes the film. Each song has its own `film/S002/plan.json`, optional `gfx/` and `look.h`. Check motion with `still --strip`, then render to `renders/720.mp4`. |
| Assemble | `assemble` reuses unchanged songs and creates `previews/pNN/` with `film.mp4`, `chapters.txt` and `inputs.json`. See [approval](review.md) before any final assembly. |

## What each session receives

`scripts/dispatch.sh` sends a new session the [references/](../references) document for its role and its working folder. It attaches no list of skills. The director chooses from the installed skills and reference videos when they help.

- **The director** is free to make plans, graphics and effect code in its own folder. To change a shared tool it makes a copy.
- **The audience** receives the film, its chapters and the credits. It does not open the director's concept, plans or code.
- **The coordinator** does not change creative work. It passes your words to the director unedited.

[Previous · Follow one musical moment](workflow.md) · [Home](../README.md) · [Next · Orca assignments and follow-ups](dispatch.md)
