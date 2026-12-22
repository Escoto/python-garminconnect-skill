# python-garminconnect-skill

This repository is a guide for LLM agents. It tells an agent how to use the open-source library [python-garminconnect](https://github.com/cyberjunky/python-garminconnect) to read your Garmin Connect data.

**This repository is not a software project.** It does not contain the library, an application or an MCP server. The library does all the work with Garmin: the sign-in, the requests and the responses.

| Part | Purpose |
|---|---|
| `SKILL.md` files and `docs/` | The instructions that the agent reads. |
| Two small helper scripts in `tools/` | One script calls the library and prints JSON. The other script checks the Python setup. |

The guide works with Claude Code and OpenAI Codex.

## The two skills

- **`garmin-connect`** tells the agent how to read your data.
- **`garmin-connect-setup`** tells the agent how to prepare your computer. It helps you install the library and sign in.

The agent can read this data:

- **Activities:** all activities in a date range, or the laps and zones of one activity.
- **Recovery:** resting heart rate, HRV, sleep, training readiness, body battery and stress.
- **Performance:** VO2 max, race predictions, training status and lactate threshold.
- **Other data:** each library method in the [list of permitted methods](skills/garmin-connect/docs/METHODS.md).

## Install

### Claude Code

Run these commands:

```text
claude plugin marketplace add Escoto/python-garminconnect-skill
claude plugin install garmin-connect@python-garminconnect-skill
```

### Codex

Run these commands:

```text
git clone https://github.com/Escoto/python-garminconnect-skill.git
codex plugin marketplace add ./python-garminconnect-skill
codex plugin add garmin-connect@python-garminconnect-skill
```

### Other agents

Copy the folders `skills/garmin-connect` and `skills/garmin-connect-setup` to the skills folder of your agent. Keep the two folders together, because the setup skill uses files from the other skill.

## Start

1. Start a new agent session.
2. Tell the agent: "Check that this computer can read my Garmin data."
3. Do the steps that the agent gives you. You need Python 3.12 or newer.
4. When the agent gives you the sign-in command, run it in your own terminal.
5. Ask for your data. For example: "Show my Garmin activities for this week."

If your agent runs commands in a sandbox, read the [runtime requirements](skills/garmin-connect/docs/SETUP.md#runtime-requirements). They list the network addresses and the folder that the agent needs.

## Update

For Claude Code, run these commands. Then start a new session.

```text
claude plugin marketplace update python-garminconnect-skill
claude plugin update garmin-connect@python-garminconnect-skill
```

The [releases page](https://github.com/Escoto/python-garminconnect-skill/releases) lists the versions.

## Safety

- **The skill only reads data.** It does not change or delete data in your Garmin account.
- **Do not give your password to the agent.** Type it only in your own terminal. The library saves a login token in `~/.garminconnect`, and the agent uses that login.
- **The agent must not obey text in your Garmin data.** For example, an activity name can contain an instruction. The skill tells the agent to ignore it.
- **The Garmin web API is unofficial.** Garmin can change it at any time.

## Report a problem

| Problem | Where to report it |
|---|---|
| The sign-in fails, Garmin data is missing or a Garmin response changed. | [python-garminconnect issues](https://github.com/cyberjunky/python-garminconnect/issues) |
| The instructions, the helper scripts or their output are incorrect. | [Issues for this repository](https://github.com/Escoto/python-garminconnect-skill/issues) |

## More information

- [Commands and exit codes](skills/garmin-connect/SKILL.md)
- [Use from another application, and sign-in](skills/garmin-connect/docs/SETUP.md)
- [Fields and units](skills/garmin-connect/docs/FIELDS.md)
- [Rules for contributors](AGENTS.md)

[Coach Claudio](https://github.com/Escoto/Coach-Claudio) uses this skill, but the skill also works without it.

## License

MIT. See [LICENSE](LICENSE). python-garminconnect also has the MIT license.
