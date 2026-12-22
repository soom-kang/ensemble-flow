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

### Matching the two copies

The installed skill and the video project are separate copies on your Mac, and updating one does not update the other. Before a new film, look for `Ensemble format 2` in the skill's `SKILL.md` and in the project's `workshop/README.md`. If either is missing, the two do not match and a new film should not start.

The format applies to new Runs, where every song in `songs.json` has `"format": 2`. A Run without it keeps its old files, with instruments as player names, and is finished with the tool version it started with. The two are never mixed in one Run.

## Inside a Run

The coordinator saves the local Orca Run response in `work/ensemble-flow/<run-id>/run.json`. All paths below start in that Run folder.

In the [drum reply example](workflow.md), the drums answer the bass 42 seconds into the second song, `S002`. Both the music map and the edit plan use 42 seconds because both count from the start of the song.

| Stage | Files and commands |
|---|---|
| Prepare | The [brief instructions](../references/brief.md) explain how `brief.md` preserves your words and exact credits, including GUEST. Resolve ambiguous names first. `players.json` gives each person an ID such as `P01`, with the name and instruments as you wrote them, a horizontal range and cutout boxes in 1920×1080 coordinates. In `songs.json`, use one entry per take and one part per source span. `players` lists the IDs of everyone who took part and `lineupStatus` is `confirmed` or `pending`. |
| Listen | `map prepare` creates MP3 clips and `music/listen/index.json`. `map measure` supplies beats, hits and energy for the whole band, without naming players. The listener retains them and adds form, roles, moments and how far the measured beats can be trusted to `music/S002.json`. Songs still `pending` wait. |
| Direct | `film/concept.md` describes the film. Each song has its own `film/S002/plan.json`, optional `gfx/` and `look.h`. In the plan, `who` protects people in the picture, `follow` chooses the sound to react to and `cues` settles or adds moments for this song. Check motion with `still --strip`, then render to `renders/720.mp4`. |
| Assemble | `assemble` reuses unchanged songs and creates `previews/pNN/` with `film.mp4`, `chapters.txt` and `inputs.json`. See [approval](review.md) before any final assembly. |

## What each session receives

`scripts/dispatch.sh` sends a new session the [references/](../references) document for its role and its working folder. It attaches no list of skills. The director chooses from the installed skills and reference videos when they help.

- **The director** is free to make plans, graphics and effect code in its own folder. To change a shared tool it makes a copy.
- **The audience** receives the film, its chapters and the credits. It does not open the director's concept, plans or code.
- **The coordinator** does not change creative work. It passes your words to the director unedited.

[Previous · Follow one musical moment](workflow.md) · [Home](../README.md) · [Next · Orca assignments and follow-ups](dispatch.md)
