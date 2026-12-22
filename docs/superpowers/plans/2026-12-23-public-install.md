# Public installation implementation plan

**Goal** Guide a new user from a public checkout or the Skills CLI to one film request.

**Architecture** Two entry pages link paired guides and diagrams. Both installation routes target the same directory.

**Tech stack** Markdown, HTML, SVG and Skills CLI.

**Spec** [Public installation and first use](../specs/2026-12-23-public-install-design.md)

## Global constraints

Keep existing user files intact. No production Run, release or changes to the installed skill.

- [x] Verify public discovery and installation in isolated homes, compare runtime files and inspect the listening packet without dispatch.
- [x] Revise both READMEs, the eight bilingual guides and their diagrams. Compare captions and links.
- [x] Review the complete reading path independently, apply supported feedback and check the final diff.
