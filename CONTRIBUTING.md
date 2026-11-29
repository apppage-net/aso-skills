# Contributing

Issues and pull requests are welcome: new skills, better frameworks, store rule
changes, translations of examples.

1. A skill is `skills/<name>/SKILL.md` with `name` (same as the folder) and a
   `description` that says what it does and when to use it, with trigger phrases.
2. Keep each skill under 500 lines. Shared detail goes in `references/` at the root.
3. Link shared files as `references/<file>.md` or `scripts/<file>.py`, then run
   `python3 scripts/sync.py` to copy them into the skill folder.
4. Add a route to `skills/aso/SKILL.md`, a row to the README, and an eval file in
   `evals/<name>.json` (query plus expected behavior).
5. Run `python3 scripts/validate.py` and `python3 scripts/check_metadata.py --self-test`.

Ground rules for content: no invented numbers (search volume, difficulty, downloads),
every finding tied to evidence, store rules with a source and a date when they are
recent or disputed, and no text copied from other projects.
