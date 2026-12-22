# Where the two repositories meet

> **This guide describes v1.1.3.** Version 2.0 has new roles and a new flow. See [SKILL.md](../SKILL.md). The guides and diagrams will be updated separately.

[English](ensemble-me.md) · [한국어](ensemble-me.ko.md) · [Ensemble Flow](../README.md)

Ensemble Flow assigns the work. [Ensemble Me](https://github.com/soom-kang/ensemble-me) supplies the room’s visual style, media and rendering tools. Open Ensemble Me in Orca to cut a film.

![C combines global instructions and local production rules in one Run.](figures/ensemble-me.svg)

[Open diagram](figures/ensemble-me.html) · [SVG](figures/ensemble-me.svg)

## Set up a Mac

Run these commands from the directory where you keep projects. Skip the clone if you already have Ensemble Me. Its [setup guide](https://github.com/soom-kang/ensemble-me#set-up-a-mac) lists the runtime requirements. Prepare Python 3.12 with uv, Node.js and npm, FFmpeg, FFprobe and installed Google Chrome.

```sh
git clone https://github.com/soom-kang/ensemble-me.git
cd ensemble-me
bash scripts/install-ensemble-flow.sh
uv sync --locked
npm --prefix remotion ci
mkdir -p input references
```

For later skill updates, finish every active Run and run only the installer in Ensemble Me. `Selected main` identifies the checkout. Wait for `Installed main` and exit 0. Open a fresh session. The project checks capabilities offline. It needs neither a project pull for a skill update nor a specific skill version.

## How instructions travel

C reads [AGENTS.md](https://github.com/soom-kang/ensemble-me/blob/main/AGENTS.md) and the common and coordinator sections of [the bindings](https://github.com/soom-kang/ensemble-me/blob/main/style/SKILL_BINDINGS.md). The eight unique, nonempty sections are common, coordinator, ingest, analysis, opus, creative, editorial and follow. Each worker gets common plus its own section. A follow-up receives common plus follow. Missing required bindings stop production.

## One cut, several renders

A first attempt could hide the bass player’s hand. C can fix the crop in a02 while the review version stays v01.

```text
cut/v01/
  attempts/a01/     media/  remotion/  renders/
  attempts/a02/     media/  remotion/  renders/
  selected-attempt.txt
  candidate.mp4     timeline.tsv     chapters.txt
  frames/           review.md
```

C applies Blue Jazz once to compatible full recordings before graphics. Each attempt uses its own silent intermediate and original audio. The project defaults to 24 fps. If timing or color metadata is uncertain, pause. Never relabel footage to force conversion.

After [visual QA](https://github.com/soom-kang/ensemble-me/blob/main/style/VISUAL_QA.md#production-and-lock), C copies the five outputs from one attempt and writes the marker last. A partial copy is not ready for review. After locking, use a new cut for changes. Older Runs keep their original layout. See [the overlay rules](https://github.com/soom-kang/ensemble-me/blob/main/style/OVERLAYS.md) before using anything beyond transparent layers.

[Next · Follow one musical cue](workflow.md)
