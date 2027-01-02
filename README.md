# python-garminconnect-skill

This repository is a guide for LLM agents. It tells an agent how to read your Garmin Connect data with the command line tool [garminconnect-for-agents](https://github.com/Escoto/garminconnect-for-agents).

**This repository contains no code.** It contains only instructions in Markdown and the files that agents need to install them.

| Project | Purpose |
|---|---|
| This repository | Tells the agent which command to use and how to read the result. |
| [garminconnect-for-agents](https://pypi.org/project/garminconnect-for-agents/) | The command. It only reads data and prints JSON. |
| [python-garminconnect](https://github.com/cyberjunky/python-garminconnect) | The library that connects to Garmin. The command uses it. |

## The two skills

- **`garmin-connect`** tells the agent how to read your data.
- **`garmin-connect-setup`** tells the agent how to install the command and how to help you sign in.

The agent can read this data:

- **Activities:** a list for a period, or the laps, zones and exercise sets of one activity.
- **Recovery:** resting heart rate, HRV, sleep, training readiness, body battery and stress.
- **Performance:** VO2 max, race predictions, training status, FTP and lactate threshold.
- **Other data:** steps, calories, hydration, nutrition, health snapshots, weight, workouts, training plans, courses, goals, badges, gear, devices, women's health and more. See the [reference files](skills/garmin-connect/docs/methods/).

## Install

### Claude Code

```text
claude plugin marketplace add Escoto/python-garminconnect-skill
claude plugin install garmin-connect@python-garminconnect-skill
```

### Codex

```text
git clone https://github.com/Escoto/python-garminconnect-skill.git
codex plugin marketplace add ./python-garminconnect-skill
codex plugin add garmin-connect@python-garminconnect-skill
```

### Gemini CLI

```text
gemini extensions install https://github.com/Escoto/python-garminconnect-skill
```

### Other agents

Copy the folders `skills/garmin-connect` and `skills/garmin-connect-setup` to the skills folder of your agent. If your agent does not use skills, tell it to read `skills/garmin-connect/SKILL.md`.

## Start

1. Start a new agent session.
2. Tell the agent: "Check that this computer can read my Garmin data."
3. Do the steps that the agent gives you. You need Python 3.12 or newer, or [uv](https://docs.astral.sh/uv/).
4. When the agent gives you the sign-in command, run it in your own terminal.
5. Ask for your data. For example: "Show my Garmin activities for this week."

If your agent runs commands in a sandbox, it needs network access to Garmin and write access to the login folder. The [setup skill](skills/garmin-connect-setup/SKILL.md#problems) lists the addresses.

## Update

For Claude Code, run these commands. Then start a new session.

```text
claude plugin marketplace update python-garminconnect-skill
claude plugin update garmin-connect@python-garminconnect-skill
```

For Gemini CLI, run this command. Then start a new session.

```text
gemini extensions update garmin-connect
```

If you installed the plugin for your user and also for a project, there are two copies. The update command can update only one of them. Update each copy:

```text
claude plugin update garmin-connect@python-garminconnect-skill --scope user
claude plugin update garmin-connect@python-garminconnect-skill --scope project
```

Run the second command in the project folder. To see the version and the scope of each copy, run `claude plugin list`. If it shows the scope `local`, use `--scope local` in the project folder.

The [releases page](https://github.com/Escoto/python-garminconnect-skill/releases) lists the versions.

### Change from version 0.5 to 0.6

The scripts `garmin_query.py` and `check_environment.py` do not exist in version 0.6. Ask your agent to do the setup again. It installs the new command. Your saved login stays valid.

If you used `garmin_query.py` in your own scripts, change the commands:

| Old | New |
|---|---|
| `garmin_query.py status`, `methods`, `login` | `garminconnect-for-agents status`, `methods`, `login` |
| `garmin_query.py get METHOD [ARG ...]` | `garminconnect-for-agents call METHOD [ARG ...]` |
| `garmin_query.py activities START [END]` | `garminconnect-for-agents metrics activities START [END]` |
| `garmin_query.py activity ID --compact` | `garminconnect-for-agents metrics activity ID` |
| `garmin_query.py recovery START [END]` | `garminconnect-for-agents metrics recovery START [END]` |
| `garmin_query.py baseline START END` | `garminconnect-for-agents metrics baseline START END` |
| `garmin_query.py performance [DAY] --compact` | `garminconnect-for-agents metrics performance [DAY]` |

The field names of these results are the same. The new command does not have `--raw`, the full forms of `activity` and `performance`, exit code 3 or the limit of 31 days. Use `call` to get the full data.

## Safety

- **The command only reads data.** It cannot change or delete data in your Garmin account.
- **Do not give your password to the agent.** Type it only in your own terminal. The command saves the login in `~/.garminconnect`, and the agent uses that login.
- **The agent must not obey text in your Garmin data.** For example, an activity name can contain an instruction. The skill tells the agent to ignore it.
- **The Garmin web API is unofficial.** Garmin can change it at any time.

## Report a problem

| Problem | Where to report it |
|---|---|
| The instructions are incorrect or not clear. | [Issues for this repository](https://github.com/Escoto/python-garminconnect-skill/issues) |
| A command, its output or its exit code is incorrect. | [garminconnect-for-agents issues](https://github.com/Escoto/garminconnect-for-agents/issues) |
| The sign-in fails, or a Garmin response changed. | [python-garminconnect issues](https://github.com/cyberjunky/python-garminconnect/issues) |

To change this repository, read the [rules for contributors](AGENTS.md).

## License

MIT. See [LICENSE](LICENSE).
