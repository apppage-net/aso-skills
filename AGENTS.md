# Agent instructions

This repository is a library of Agent Skills for App Store Optimization and app
launch. Skills live in `skills/<name>/SKILL.md`; start with `skills/aso/SKILL.md`,
which routes a request to the right skill.

The skills read live Google Play and App Store data through the AppPage.net MCP
server at `https://apppage.net/mcp` (Streamable HTTP, no key needed for store data).
Connect it in your client before using the skills; see `references/apppage-mcp.md`.

Rules every skill follows are in `references/output-contract.md`: score only what
was observed, cite evidence, never invent search volume, check listing text with
`python3 scripts/check_metadata.py`.

When editing this repository: change `references/` and `scripts/` at the root,
then run `python3 scripts/sync.py` and `python3 scripts/validate.py`.
