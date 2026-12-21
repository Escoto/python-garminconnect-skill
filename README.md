# python-garminconnect-skill

An agent skill for Claude Code and OpenAI Codex that reads your Garmin Connect data from the console with [python-garminconnect](https://github.com/cyberjunky/python-garminconnect). It has no MCP server. The caller runs the read-only CLI and gets JSON back.

- **Activities** for a date range, as flat metric rows (`date`, `type`, `duration_min`, `distance_km`, HR, power, training effect …)
- **One activity** in depth: splits, heart-rate and power zones
- **Daily recovery:** resting HR, HRV, sleep hours and score, training readiness, body battery, stress
- **Performance:** VO2 max, race predictions, training status, lactate threshold
- **Any allowlisted read method** of the library, through `get`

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

Claude Code also accepts a checkout path in place of `Escoto/python-garminconnect-skill`. Releases are tagged `vX.Y.Z` and listed under [Releases](https://github.com/Escoto/python-garminconnect-skill/releases). Start a new session and look for `garmin-connect:garmin-connect`. Claude Code exposes `/garmin-connect:garmin-connect`. In Codex select the skill via `/skills` or the skill picker. Refresh cached installs after updates.

If your agent runs commands in a sandbox, allow network access to `connectapi.garmin.com` and `diauth.garmin.com` and write access to the token folder (default `.garminconnect` in your home). Otherwise queries fail with exit code 6 or lose refreshed logins. See [runtime requirements](skills/garmin-connect/docs/SETUP.md#runtime-requirements).

For standalone installations, register the entire `skills/garmin-connect` folder with the client's skill discovery mechanism.

## Migration from 0.2.0

Replace either former launcher with the caller's invocation of `tools/garmin_query.py` relative to the installed skill directory. Keep arguments, account selection and result handling unchanged. The plugin does not configure the caller.

## Development

Run `python -B -m unittest discover -s tests -v` using your chosen interpreter. Core tests use a fake client. With the provider dependencies installed the contract tests exercise the real library with a mocked transport. No account is needed. See [AGENTS.md](AGENTS.md) for contribution guidelines.

## License

MIT. See [LICENSE](LICENSE). python-garminconnect is also MIT licensed.
