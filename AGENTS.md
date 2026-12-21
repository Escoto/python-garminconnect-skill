# Contributor guide (for people and agents changing this repository)

This repository ships two agent skills, `garmin-connect` and `garmin-connect-setup`, as one Claude Code plugin and one Codex plugin. It is not a place to fetch your own Garmin data. Use the installed skill for that.

## Layout
- `skills/garmin-connect/`: the whole product, **self-contained**. A skill-only install delivers just this folder, so nothing in it may refer to files outside it. `SKILL.md` is what agents load. `docs/` holds the reference it links to. `tools/` holds the single portable CLI.
- `skills/garmin-connect-setup/`: a step-by-step recipe that finds or prepares a Python environment for `garmin-connect`. `tools/check_environment.py` only reads and prints JSON with a `next_step`. This skill needs `garmin-connect` beside it (it reads that skill's `requirements.txt` and points to its CLI), so install both together. Write it in simplified technical English (ASD-STE100 style): short sentences, one instruction per sentence, imperative verbs, the same word for the same thing. Platform-specific setup knowledge belongs here, never in `garmin-connect`.
- `.claude-plugin/`: the Claude Code plugin and marketplace manifests. The plugin root is the repository root. Codex reads the same marketplace file.
- `.codex-plugin/plugin.json`: the Codex plugin manifest.

## Rules
1. **Read-only, always.** `READ_METHODS` in `tools/garmin_query.py` is the allowlist. Add a method only after reading its source in the installed library and confirming it only reads. Add it to `docs/METHODS.md` in the same change. Never add a generic passthrough that skips the allowlist.
2. **No credentials through the agent.** `login` stays interactive and refuses to run without a TTY. Commands load the saved token only and never accept an email, password or MFA code as an argument or environment variable.
3. **No secrets, no personal data** in any file or commit. Never commit real Garmin responses or tokens.
4. **Versions move together.** `version` in `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and the plugin entry of `.claude-plugin/marketplace.json`, `metadata.version` in both `SKILL.md` files and `VERSION` in `tools/garmin_query.py` must be equal. Add a `## X.Y.Z` section to `CHANGELOG.md`. A release is the tag `vX.Y.Z` on the commit that carries that version.
5. **`SKILL.md` follows the Agent Skills specification.** `name` equals the folder name, `description` is at most 1024 characters, and the file stays under 500 lines. Keep it short. Details go in `docs/`.
6. **Stay agent-neutral and environment-neutral** in `skills/garmin-connect/`. The caller chooses the execution environment, interpreter and account. Keep host launchers, system specifications and coaching workflows out of the skill. Agent installation details belong in `README.md` or the manifest folders.
7. **One copy of everything.** Do not duplicate the skill for a second agent. Add install instructions instead.
8. **Dependencies:** the CLI needs only the standard library plus `garminconnect` (imported lazily, so `--help` and `methods` work without it). Keep `requirements.txt` pinned to a verified minor version range. Feature requests for how Garmin is accessed go to python-garminconnect, not here.
9. **Line endings:** `.gitattributes` is `* -text`, because the plugin directory refuses attributes that rewrite file contents. Commit every file with LF.
