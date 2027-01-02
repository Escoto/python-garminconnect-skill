# Contributor guide

This guide is for people and agents that change this repository.

## Purpose of this repository

This repository is a guide for LLM agents. It tells an agent how to read Garmin Connect data with the command [garminconnect-for-agents](https://github.com/Escoto/garminconnect-for-agents).

- It contains instructions in Markdown and the plugin manifests. It contains no code.
- The command does all the work. Its repository contains the code, the list of permitted methods and the tests.
- Do not use this repository to read your own Garmin data. Use the installed skill.

## Contents

| Path | Contents |
|---|---|
| `skills/garmin-connect/SKILL.md` | The instructions to read data. Agents load this file first. |
| `skills/garmin-connect/docs/METRICS.md` | The five metrics and their fields. |
| `skills/garmin-connect/docs/methods/` | The permitted methods, one file for each group. |
| `skills/garmin-connect-setup/SKILL.md` | The steps to prepare a computer and sign in. |
| `skills/*/agents/openai.yaml` | The names and descriptions that Codex shows. |
| `.claude-plugin/` | The Claude Code plugin and marketplace manifests, and the icon. Codex also reads the marketplace file. |
| `.codex-plugin/plugin.json` | The Codex plugin manifest. |
| `gemini-extension.json` | The Gemini CLI extension manifest. |

## Safety rules

1. **No executable code.** Do not add scripts or dependency files. Examples of commands are permitted. If a command is missing, open an issue for garminconnect-for-agents.
2. **Only read Garmin data.** Do not tell an agent to use the Python library directly or to change data.
3. **Keep credentials away from the agent.** Only the user runs `login` and `logout`, in an interactive terminal.
4. **Do not commit secrets or personal data.** This includes tokens and real Garmin values.

## Content rules

1. **Obey the size limits.** Agents pay for each word that they load.

   | File | Maximum |
   |---|---|
   | `garmin-connect/SKILL.md` | 700 words |
   | Each file in `docs/` | 600 words |
   | `garmin-connect-setup/SKILL.md` | 900 words |

2. **One reference file for each question.** For a usual question, an agent loads `SKILL.md` and not more than one file from `docs/`.
3. **Write each fact one time.** Do not copy full JSON responses. Name the 3 to 6 most important fields.
4. **Keep the skills neutral.** Do not name an application, an agent or a training plan. Put the installation instructions for agents in `README.md`.
5. **Keep `garmin-connect` self-contained.** Some users install only that folder. Do not link to files outside it.
6. **Put platform instructions in `garmin-connect-setup`.**
7. **Write in simplified technical English (ASD-STE100 style).** Use short sentences, one instruction in each sentence, and the same word for the same thing.
8. **Obey the Agent Skills specification.** In `SKILL.md`, `name` is the folder name and `description` has a maximum of 1024 characters.
9. **Keep one copy of each skill.** Do not make a copy for a different agent.

## Update for a new version of the command

1. Compare the output of `garminconnect-for-agents methods` with `docs/methods/`. The files must contain each method one time, and no other method.
2. Run each new method. Write down its fields, units and size. Do not write its values.
3. Change the version range in `garmin-connect-setup/SKILL.md` and the tested version in `garmin-connect/SKILL.md`.

## Line endings

Commit all files with LF. Do not change `* -text` in `.gitattributes`, because the plugin directory refuses attributes that change file contents.

## Release a version

1. Set the same version in these six places:
   - `version` in `.claude-plugin/plugin.json`
   - `version` of the plugin entry in `.claude-plugin/marketplace.json`
   - `version` in `.codex-plugin/plugin.json`
   - `version` in `gemini-extension.json`
   - `metadata.version` in the two `SKILL.md` files
2. Install the plugin in a new session. Ask one question for each metric, and one question that needs `call`.
3. Commit the change. Add the tag `vX.Y.Z` to that commit.
