---
name: garmin-connect-setup
description: Prepare a computer to read Garmin Connect data. Finds Python 3.12 or newer, makes a virtual environment, installs the garminconnect-for-agents package and guides the user through the Garmin sign-in. Use before the first Garmin query on a computer, when the garminconnect-for-agents command does not start, when Garmin rejects the login, or when the user asks how to set up or sign in.
license: MIT
metadata:
  version: "0.6.0"
---

# Garmin Connect setup

Do the steps in order. If the user asks only for the sign-in command and the setup is complete, give only that command.

## Rules

- Ask before you make a virtual environment or install a package. Checks do not need permission.
- Never change the system Python. Do not use `sudo pip`, `pip install --user` or `--break-system-packages`.
- The user runs system installers, `sudo` commands and the Garmin sign-in. Give the command. Do not run it.
- The user types the email, password and MFA code only in the terminal. Never ask for them.
- Never open, copy or move the files in `~/.garminconnect`.
- Give the user one step at a time, in short sentences.
- If the same step fails two times, stop. Tell the user which step failed.

## 1. Select the computer

Find out which terminal the user uses. Windows and WSL have different home folders, so they have different logins. Do the setup, the sign-in and the queries on the same system and with the same user.

## 2. Check for an existing setup

Run the command with `--version`. Try the short name `garminconnect-for-agents` first, then the full command:

| System | Full command |
|---|---|
| Windows PowerShell | `& "$HOME\.garminconnect-venv\Scripts\garminconnect-for-agents.exe"` |
| macOS, Linux, WSL | `~/.garminconnect-venv/bin/garminconnect-for-agents` |

If it shows version 0.1.x, go to step 6. If it does not start, ask the user if the package is in a different folder.

If the user has uv, you do not need a virtual environment. Ask first, because this command downloads the package. Then use it as the full command and go to step 6:

```text
uvx --from "garminconnect-for-agents>=0.1.0,<0.2" garminconnect-for-agents --version
```

## 3. Find Python 3.12 or newer

- **Windows:** Run `py -0p`. It lists each Python with its path. Ignore paths that contain `WindowsApps`.
- **macOS, Linux, WSL:** Try `python3.14`, `python3.13`, `python3.12` and `python3` with `--version`.

If there is none, see "Problems".

## 4. Make a virtual environment

A virtual environment is a separate folder for Python packages.

If `.garminconnect-venv` exists in the home folder and its Python is 3.12 or newer, go to step 5. If it does not work, do not change it. Use a different folder name in all steps.

Replace `PYTHON` with the Python from step 3.

Windows PowerShell:

```powershell
& "PYTHON" -m venv "$HOME\.garminconnect-venv"
```

macOS, Linux, WSL:

```bash
PYTHON -m venv ~/.garminconnect-venv
```

## 5. Install the package

Windows PowerShell:

```powershell
& "$HOME\.garminconnect-venv\Scripts\python.exe" -m pip install "garminconnect-for-agents>=0.1.0,<0.2"
```

macOS, Linux, WSL:

```bash
~/.garminconnect-venv/bin/python -m pip install "garminconnect-for-agents>=0.1.0,<0.2"
```

Then do the check in step 2 again.

## 6. Check the login

Run the command from step 2 with `status`.

| Exit code | Action |
|---|---|
| 0 | The setup is complete. If `token_writable` is `false`, see "Problems". |
| 4 | Do step 7. |
| 5 | Garmin is limiting requests. Stop. Try again later. |
| 6 | Obey the message on stderr. Try again one time at most. Then see "Problems". |

## 7. Ask the user to sign in

Give the user one command for their terminal: the full command from step 2 with `login`. If Garmin rejected the saved login, use `login --replace`. If the new sign-in fails, the old login stays.

Tell the user: "Run this command in your terminal. It asks for your Garmin email, your password and, if necessary, a code. It saves the login on this computer. Reply here when it is complete."

Wait for the reply. Then do step 6 again.

Use the full command for all Garmin queries. Do not write paths of this computer into shared files.

## Problems

| Problem | Solution |
|---|---|
| No Python 3.12 or newer | Windows and macOS: the user installs it from [python.org](https://www.python.org/downloads/). Ubuntu 24.04 or newer: the user runs `sudo apt install python3 python3-venv`. Older Ubuntu: suggest uv or an upgrade. Then open a new terminal. |
| `ensurepip is not available` on Ubuntu | The user runs `sudo apt install python3-venv`. Then do step 4 again. If the failed step made the folder, add `--clear` to the command. |
| `token_writable` is `false` | Garmin can refresh the login during a query, and the command must save it. Ask the user to permit write access to `~/.garminconnect`. Do not change the permissions yourself. |
| Garmin is unreachable | Check the internet connection, VPN and proxy. In a sandbox, ask the user to permit HTTPS to `connectapi.garmin.com` and `diauth.garmin.com`. The sign-in also uses `sso.garmin.com`. |
| pip cannot download the package | Ask the user to permit HTTPS to `pypi.org` and `files.pythonhosted.org`. |
| Garmin rejects the login | Make sure that the system and the user are the same as at the sign-in. Then do step 7. |
| "Another command is using the login" | Wait until the other query is complete. Do not delete the lock file. |
