# Provider interface

[The provider](../tools/garmin_query.py) is one Python file. It behaves the same on every operating system. It needs Python 3.12 or newer (the minimum of python-garminconnect) with the packages in the [dependency list](../requirements.txt). The provider does not install software or choose a runtime. The user or calling application supplies the interpreter. To find or prepare one, step by step, use the `garmin-connect-setup` skill.

## Invocation

Supply the subcommand and arguments as separate values to the entry point. For example, a caller can request a week of activity data with this argument list.

```json
["activities", "2026-04-06", "2026-04-12"]
```

Preserve the exit code and stderr separately from stdout. Parse successful query output as JSON. `--version` and `methods` work offline without a login. Check `status` before requesting account data.

## Runtime requirements

- **Network:** every account query needs outbound HTTPS to Garmin. Queries use `connectapi.garmin.com`. Login refresh uses `diauth.garmin.com`. Sign-in also uses `sso.garmin.com`. If commands run in a sandbox, allow these hosts.
- **Writable token folder:** Garmin can refresh the login during any request. The library then rewrites `garmin_tokens.json`, so the process that runs queries must be able to write the token folder. Otherwise a refreshed login is lost and a later query can need a new sign-in. `status` reports `token_writable`. Each query also warns on stderr when the folder is not writable.
- **One query at a time per login:** queries that use the same token folder take turns automatically through `.garmin_tokens.lock` in that folder. A query waits up to 60 seconds and then exits with code 6. The operating system releases the lock if a process stops. Leave the lock file in place.

## Account selection

The CLI always uses `~/.garminconnect/garmin_tokens.json` in the current user's home. Use the same user and runtime host for sign-in and queries. The CLI ignores `GARMINTOKENS` and rejects `--tokenstore`. If you previously used a different location, sign in again. Do not copy tokens.

## User-only sign-in

Run the entry point with `login` in your interactive terminal. Supply your email, password and MFA code only at the prompts. The library stores a refreshable login in `garmin_tokens.json`. Verify with `status`. Never share credentials or tokens with an agent.

`login` refuses to overwrite an existing login. When Garmin rejects the saved login (exit code 4), or to switch accounts, run `login --replace` in the same way. It signs in with your credentials into an empty staging folder and replaces the saved login only after the new one is saved. If sign-in fails, the old login stays as it was.

Replacing or deleting a local login does not revoke it at Garmin.
