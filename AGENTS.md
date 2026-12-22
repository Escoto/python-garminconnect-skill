# Contributor guide

This guide is for people and agents that change this repository.

## Purpose of this repository

This repository is a guide for LLM agents. It tells an agent how to use the open-source library [python-garminconnect](https://github.com/cyberjunky/python-garminconnect) to read Garmin Connect data.

- It is not a software project. The main content is instructions in Markdown.
- It does not contain the library. The library does all the work with Garmin.
- It has two small helper scripts. Keep them small.
- Do not use this repository to read your own Garmin data. Use the installed skill.

## Contents

| Path | Contents |
|---|---|
| `skills/garmin-connect/SKILL.md` | The instructions to read data. Agents load this file first. |
| `skills/garmin-connect/docs/` | The details: setup, fields and permitted methods. |
| `skills/garmin-connect/tools/garmin_query.py` | The helper script that calls the library and prints JSON. |
| `skills/garmin-connect-setup/SKILL.md` | The steps to prepare a computer and sign in. |
| `skills/garmin-connect-setup/tools/check_environment.py` | The helper script that checks the Python setup. It only reads, and it prints JSON with a `next_step`. |
| `.claude-plugin/` | The Claude Code plugin and marketplace manifests. Codex also reads the marketplace file. |
| `.codex-plugin/plugin.json` | The Codex plugin manifest. |

## Safety rules

1. **Only read Garmin data.** `READ_METHODS` in `garmin_query.py` is the list of permitted methods. Do not add a way to call other methods.
2. **Check each new method.** Before you add a method, read its source in the library and make sure that it only reads. Add it to `docs/METHODS.md` in the same change.
3. **Keep credentials away from the agent.** Only the user runs `login`, in an interactive terminal. All other commands use the saved login. Do not accept an email, password or MFA code as an argument or environment variable.
4. **Do not commit secrets or personal data.** This includes tokens and real Garmin responses.

## Content rules

1. **Keep `garmin-connect` self-contained.** Some users install only that folder. Do not refer to files outside it.
2. **Keep `garmin-connect` neutral.** The caller selects the agent, the computer, the Python and the account. Do not add instructions for one agent, one operating system or a training plan.
3. **Put platform instructions in `garmin-connect-setup`.** This skill uses files from `garmin-connect`, so users must install the two folders together.
4. **Write `garmin-connect-setup` in simplified technical English (ASD-STE100 style).** Use short sentences, one instruction in each sentence, and the same word for the same thing.
5. **Obey the Agent Skills specification.** In `SKILL.md`, `name` is the folder name and `description` has a maximum of 1024 characters. Keep the file short, with fewer than 500 lines. Put details in `docs/`.
6. **Keep one copy of each skill.** Do not make a copy for a different agent. Put installation instructions for agents in `README.md` or the manifest folders.
7. **Send library requests to python-garminconnect.** Changes to how Garmin is accessed do not belong here.

## Technical rules

1. **Dependencies:** `garmin_query.py` uses only the standard library and `garminconnect`. Import `garminconnect` only when a command needs it, so that `--help` and `methods` work without it. In `requirements.txt`, keep it in a version range that you verified.
2. **Line endings:** Commit all files with LF. Do not change `* -text` in `.gitattributes`, because the plugin directory refuses attributes that change file contents.

## Release a version

1. Set the same version in these six places:
   - `version` in `.claude-plugin/plugin.json`
   - `version` of the plugin entry in `.claude-plugin/marketplace.json`
   - `version` in `.codex-plugin/plugin.json`
   - `metadata.version` in the two `SKILL.md` files
   - `VERSION` in `garmin_query.py`
2. Run `garmin_query.py` with `--version`, `methods` and `status`. Make sure that each command is successful.
3. Commit the change. Add the tag `vX.Y.Z` to that commit.
