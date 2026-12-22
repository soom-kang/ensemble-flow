# Where the two repositories meet

**English** · [한국어](ensemble-me.ko.md) · [Ensemble Flow](../README.md)

Ensemble Flow decides the roles, their order and when you are asked. [Ensemble Me](https://github.com/soom-kang/ensemble-me) holds the direction, the production tools and the recordings. Open Ensemble Me in Orca to make a film.

![The coordinator connects the global skill and the video project in one Run.](figures/ensemble-me.svg)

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

Install the global skill with [this repository's installer](setup.md#install-the-skill).

## What the project must provide

The coordinator checks for these files at the start. If one is missing, it says which and stops. Another video project works too, as long as it provides them.

| File | Purpose | Read by |
|---|---|---|
| `AGENTS.md` | Fixed rules that cannot be changed | Coordinator, director |
| `style/DIRECTION.md` | What the user wants and what they have said | Director |
| `style/VISUAL_QA.md` | What the audience reports | Audience |
| `workshop/workshop.py` | Stills, renders, assembly and the approval record | Coordinator, director |

`workshop.py` must provide the commands `still`, `render`, `map`, `assemble` and `approve`. Their use is described in [Ensemble Me's workshop guide](https://github.com/soom-kang/ensemble-me/blob/main/workshop/README.md) (Korean).

## What each session receives

`scripts/dispatch.sh` sends a new session the [references/](../references) document for its role and its working folder. It attaches no list of skills. The director chooses from the installed skills and reference videos when they help.

- **The director** is free to make plans, graphics and effect code in its own folder. To change a shared tool it makes a copy.
- **The audience** receives the film, its chapters and the credits. It does not open the director's concept, plans or code.
- **The coordinator** does not change creative work. It passes your words to the director unedited.

[Next · Follow one musical moment](workflow.md)
