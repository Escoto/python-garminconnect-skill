# python-garminconnect-skill

An agent skill for Claude Code and OpenAI Codex that reads your Garmin Connect data from the console with [python-garminconnect](https://github.com/cyberjunky/python-garminconnect). It has no MCP server. The caller runs the read-only CLI and gets JSON back.

- **Activities** for a date range, as flat metric rows (`date`, `type`, `duration_min`, `distance_km`, HR, power, training effect …)
- **One activity** in depth: splits, heart-rate and power zones
- **Daily recovery:** resting HR, HRV, sleep hours and score, training readiness, body battery, stress
- **Performance:** VO2 max, race predictions, training status, lactate threshold
- **Any allowlisted read method** of the library, through `get`

The plugin has two skills:

- **`garmin-connect`** reads the data.
- **`garmin-connect-setup`** checks the computer step by step, in simple English. It finds a Python that can run the tool. If there is none, it helps you make a virtual environment, install the library and sign in. Ask your agent, for example, "Check that this computer can read my Garmin data."

It is built as a dependency for [Coach Claudio](https://github.com/Escoto/Coach-Claudio), but it works on its own.

## Built on python-garminconnect

This skill is a thin, read-only layer on top of [cyberjunky/python-garminconnect](https://github.com/cyberjunky/python-garminconnect). That library does all the work of talking to Garmin: sign-in, MFA, token storage and refresh, endpoints, request limits and response formats. This repository only adds what an agent needs to use it safely: an allowlist of read methods, argument checks, normalised JSON output, exit codes and the skill instructions.

**Report Garmin interaction issues upstream.** A missing endpoint, a broken sign-in, a changed response, a new metric or any other improvement to how Garmin is accessed belongs in [python-garminconnect](https://github.com/cyberjunky/python-garminconnect/issues), not here. Once a release of the library supports it, this skill can expose it. Issues for this repository are about the skill itself: its commands, output fields, documentation and agent compatibility.

## Safety model

- **Read-only.** Commands call only an allowlist of read methods (`READ_METHODS` in `skills/garmin-connect/tools/garmin_query.py`). The CLI exposes no Garmin data mutations or file downloads.
- **The agent never sees your password.** The user runs `login` interactively in their own terminal, and `login --replace` to sign in again. Later commands use the saved login.
- **Returned data is treated as untrusted.** The skill tells the agent never to follow text found in activity names or notes.
- python-garminconnect uses Garmin's **unofficial** web API. Garmin can change it at any time.

## Calling applications

Any agent or application runs [the provider](skills/garmin-connect/tools/garmin_query.py) the same way on macOS, Linux or Windows. It needs a Python 3.12 or newer interpreter with the [requirements](skills/garmin-connect/requirements.txt) installed, outbound HTTPS to Garmin and a writable token folder. The [skill](skills/garmin-connect/SKILL.md) describes the read operations, fields, warnings and exit codes for all clients. Callers such as Coach Claudio choose dates, workflows and storage.

For example, to review one week the caller can send the following argument lists separately after a successful `status` check.

```json
["activities", "2026-04-06", "2026-04-12"]
["recovery", "2026-04-06", "2026-04-12"]
["performance", "2026-04-12", "--compact"]
```

See the [provider interface and sign-in guide](skills/garmin-connect/docs/SETUP.md), [field definitions](skills/garmin-connect/docs/FIELDS.md) and [allowed reads](skills/garmin-connect/docs/METHODS.md).

## Install the plugin

### Claude Code

```text
claude plugin marketplace add Escoto/python-garminconnect-skill
claude plugin install garmin-connect@python-garminconnect-skill
```

### Codex

Register the marketplace from a checkout of this repository.

```text
git clone https://github.com/Escoto/python-garminconnect-skill.git
codex plugin marketplace add ./python-garminconnect-skill
codex plugin add garmin-connect@python-garminconnect-skill
```

Claude Code also accepts a checkout path in place of `Escoto/python-garminconnect-skill`. Releases are tagged `vX.Y.Z` and listed under [Releases](https://github.com/Escoto/python-garminconnect-skill/releases). Start a new session and look for the two skills `garmin-connect:garmin-connect` and `garmin-connect:garmin-connect-setup`. In Codex select a skill via `/skills` or the skill picker. On a new computer, ask the agent to check that it can read your Garmin data. The setup skill then guides you step by step.

To update an existing Claude Code install, run these commands and start a new session:

```text
claude plugin marketplace update python-garminconnect-skill
claude plugin update garmin-connect@python-garminconnect-skill
```

If your agent runs commands in a sandbox, allow network access to `connectapi.garmin.com` and `diauth.garmin.com` and write access to `.garminconnect` in your home. Otherwise queries fail with exit code 6 or lose refreshed logins. See [runtime requirements](skills/garmin-connect/docs/SETUP.md#runtime-requirements).

For standalone installations, register both folders, `skills/garmin-connect` and `skills/garmin-connect-setup`, with the client's skill discovery mechanism. The setup skill needs the other one beside it.

## Login storage in 0.5.0

All commands use `~/.garminconnect/garmin_tokens.json`. The checker only checks file metadata. Custom token folders are no longer supported. If your previous login used another folder, sign in again in your own terminal. Keep the same user and host for queries. Windows and Ubuntu in WSL have separate homes.

## Development

This repository has no test suite or CI. Garmin access is the job of python-garminconnect and is tested there. Before a release, run `--version`, `methods` and `status` with the CLI, and keep the versions listed in [AGENTS.md](AGENTS.md) equal.

## License

MIT. See [LICENSE](LICENSE). python-garminconnect is also MIT licensed.
