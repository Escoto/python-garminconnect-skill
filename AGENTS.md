# Contributor guide (for people and agents changing this repository)

This repository ships one agent skill, `garmin-connect`, as a Claude Code plugin and a Codex plugin. It is not a place to fetch your own Garmin data. Use the installed skill for that.

## Layout
- `skills/garmin-connect/`: the whole product, **self-contained**. A skill-only install delivers just this folder, so nothing in it may refer to files outside it. `SKILL.md` is what agents load. `docs/` holds the reference it links to. `tools/` holds the single portable CLI.
- `.claude-plugin/`: the Claude Code plugin and marketplace manifests. The plugin root is the repository root. Codex reads the same marketplace file.
- `.codex-plugin/plugin.json`: the Codex plugin manifest.
- `tests/`: unit tests. `make test` runs them all. They must pass before every commit.

## Rules
1. **Read-only, always.** `READ_METHODS` in `tools/garmin_query.py` is the allowlist. Add a method only after reading its source in the installed library and confirming it only reads. Add it to `docs/METHODS.md` in the same change. Never add a generic passthrough that skips the allowlist.
2. **No credentials through the agent.** `login` stays interactive and refuses to run without a TTY. Commands load the saved token only and never accept an email, password or MFA code as an argument or environment variable.
3. **No secrets, no personal data** in any file, test or commit. Tests use obviously fake values and a fake client. Never commit real Garmin responses.
4. **Versions move together.** `version` in `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and the plugin entry of `.claude-plugin/marketplace.json`, `metadata.version` in `SKILL.md` and `VERSION` in `tools/garmin_query.py` must be equal (a test checks it). Add a `## X.Y.Z` section to `CHANGELOG.md`. A release is the tag `vX.Y.Z` on the commit that carries that version.
5. **`SKILL.md` follows the Agent Skills specification.** `name` equals the folder name, `description` is at most 1024 characters, and the file stays under 500 lines (a test checks this). Keep it short. Details go in `docs/`.
6. **Stay agent-neutral and environment-neutral** in `skills/garmin-connect/`. The caller chooses the execution environment, interpreter and account. Keep host launchers, system specifications and coaching workflows out of the skill. Agent installation details belong in `README.md` or the manifest folders.
7. **One copy of everything.** Do not duplicate the skill for a second agent. Add install instructions instead.
8. **Dependencies:** the CLI needs only the standard library plus `garminconnect` (imported lazily, so `--help`, `methods` and the tests work without it). Keep `requirements.txt` pinned to a tested minor version range.
9. **Line endings:** `.gitattributes` is `* -text`, because the plugin directory refuses attributes that rewrite file contents. Commit every file with LF.
