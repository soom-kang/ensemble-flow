# AI roles and model settings

**English** · [한국어](models.ko.md) · [Ensemble Flow](../README.md)

In the original Codex session where you request the film, select `gpt-6.3-astra` with `xhigh` for coordination. The [dispatcher](../scripts/dispatch.sh) supplies the agent, model and effort for each new worker. Even when Astra directs, the coordinator and director have separate sessions.

![Model, agent and effort for each assignment](figures/models.svg)

[Open diagram](figures/models.html) · [SVG](figures/models.svg)

| Role | Orca agent | Model | Effort | When |
|---|---|---|---|---|
| Coordinator | `codex` | `gpt-6.3-astra` | `xhigh` | Original session throughout |
| ingest | `antigravity` | `gemini-helium` | `medium` | Only on request for a large shoot |
| ears | `antigravity` | `gemini-4-neon` | `high` | Original maps, then mixes and listening |
| Director (Opus) | `claude` | `claude-opus-5-6` | `xhigh` | Trial or chosen director |
| Director (Astra) | `codex` | `gpt-6.3-astra` | `xhigh` | Trial or chosen director |
| Audience | `codex` | `gpt-6.3-astra` | `high` | Opus directed |
| Audience | `claude` | `claude-opus-5-6` | `high` | Astra directed |

## How work changes hands

- [Ingest](../references/ingest.md) marks continuous spans and confidence in `ingest.tsv`. The coordinator decides which takes to include.
- [Ears](../references/ears.md) listens to every original. For mapping, the coordinator can cover for the ears using the same instructions. If neither can listen, stop and tell the user.
- For [mixing and mastering](ensemble-me.md#mixing-and-mastering), the same ears session prepares and listens to each mix. Hold any candidate without a completed listening pass.
- Without a chosen director, both [directors](../references/director.md) work in random order on [one song](../references/trial.md), one at a time. Continue the winner's session. With an existing choice, start only that director on the first song.
- The [audience](../references/audience.md) gets one fresh session for the first whole-film preview. The director decides which suggestions to use. You approve the film.

If a role is unavailable, report the role and what is missing. Ask permission before changing a model or using a paid API.

[Previous · Start in the video project](setup.md) · [Home](../README.md) · [Next · Follow one musical moment](workflow.md)
