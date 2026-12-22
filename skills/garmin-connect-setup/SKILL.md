---
name: garmin-connect-setup
description: Check and repair, step by step and in simple English, the computer setup that the garmin-connect skill needs. Checks Python, pip, the virtual environment, the Garmin library and the Garmin sign-in. Use before the first Garmin query on a computer, when the garmin-connect CLI cannot start or exits with code 3, or when the user asks how to set up or sign in.
license: MIT
metadata:
  version: "0.5.5"
---

# Garmin Connect setup

This skill is a recipe. Do the steps in order. The recipe finds a Python that can run the garmin-connect skill. If there is no such Python, it helps the user make one.

The recipe supports Windows, macOS and Ubuntu, including Ubuntu in WSL. Users of other Linux systems can usually do the setup themselves. Give them less help.

## 1. Talk to the user

The user is possibly not technical. Use simple, exact English and a neutral, professional tone, like good product documentation.

- Write short sentences. Put one instruction in each sentence.
- Give one step at a time. Wait for the result before you give the next step.
- State facts. Do not add reassurance, praise, apologies or "please" to each sentence.
- Use the exact names: Python, pip, virtual environment, the `garminconnect` library, the garmin-connect skill, Garmin Connect. Do not say "the Garmin software" or "the Garmin tool".
- Before each command, say in one sentence what it does and what it asks for.
- Ask for permission with one short, direct question, for example "Create it?".
- Put a command alone in a code block. Do not add a prompt symbol, `$` or `!`.
- When a step fails, say what failed and the next step. Do not show long error text.
- Use the sentences after "Say" in this recipe. You can change them a little to fit the conversation.
- If the user only asks for the sign-in command and the setup is complete, give only that command.

Explain a technical word the first time you use it:

| Word | Explanation for the user |
|---|---|
| Python | The programming language that runs the garmin-connect skill. |
| Virtual environment | A separate folder for Python packages. Changes in it do not affect other programs. |
| pip | The Python package installer. |
| `garminconnect` library | The open-source Python library that the skill uses to read your data from Garmin Connect. |
| Terminal | The program where you type commands, for example PowerShell or the Ubuntu terminal. |
| Sign-in | A one-time step that saves a login token in `~/.garminconnect`. |

## 2. Rules

- You can run the checks in this recipe at any time. They do not change the computer.
- Ask before you make a virtual environment, repair pip or install packages. Say what will change. Run the command only after the user says yes.
- The user runs installers, administrator commands (for example `sudo`) and the Garmin sign-in. Give the command. Do not run it yourself.
- Never install software into the system Python. Never use `sudo pip`, `pip install --user` or `--break-system-packages`.
- Never ask for the Garmin email, password or verification code. If the user starts to give them in the conversation, tell them to type them only in their terminal. Never open, show, copy or move the login file. Do not show environment variables or long error text.
- The Garmin login is always in `~/.garminconnect/garmin_tokens.json`. This is in the home folder of the user who runs the tool. Windows and Ubuntu in WSL have different home folders. Use the same computer and the same user for sign-in and for queries.
- Your shell is not the user's terminal. Aliases from the user's terminal do not work in your shell. Always use full paths. Do not rely on an alias or on an activated virtual environment.
- If the same fix fails two times, stop. Tell the user which step failed.

## 3. Find the user's terminal

The commands for the user must fit their terminal. Find the terminal where the user types commands. If you are not sure, ask one question.

Say: "Which terminal do you use: PowerShell, Command Prompt, or a macOS or Ubuntu terminal?"

| User's terminal | Checker option |
|---|---|
| Windows PowerShell | `--shell powershell` |
| Windows Command Prompt | `--shell cmd` |
| macOS Terminal, Ubuntu or WSL | `--shell posix` |

The commands that you run must fit your own shell. If your shell is different from the user's terminal, run the checker again with the option for your shell. Use `--shell posix` for Git Bash. Use that output only for the commands that you run. Give the user only commands from the output for their terminal.

Do all checks on the same computer as the user's terminal. In WSL, use the Ubuntu Python. Do not use the Windows Python.

## 4. Find a Python command

Try the Pythons in this order. Use the first one that starts and shows version 3.12 or newer.

1. The Python that the user or the calling application gave you.
2. The Python in the default virtual environment. This is the folder `.garminconnect-venv` in the user's home folder. Its Python is `Scripts\python.exe` on Windows and `bin/python` on macOS and Ubuntu.
3. The other Pythons on the computer:

| System | How to find them |
|---|---|
| Windows | Run `py -0p` to list the installed Pythons and their paths. Then run `where.exe python`. |
| macOS and Ubuntu | Try `python3.14`, `python3.13`, `python3.12`, `python3`, then `python`. |

Check each Python with `--version`. Use its full path in all later commands.

On Windows:

- Ignore paths that contain `WindowsApps`. They open the Microsoft Store. They are not Python.
- Before you run `py`, set `PYTHON_MANAGER_AUTOMATIC_INSTALL=false` for that command only. Then the Python install manager does not start an installation.

If no Python works, do "No Python" in step 6.

## 5. Run the checker

The checker is [tools/check_environment.py](tools/check_environment.py), relative to this file. Run it with the Python from step 4 and the option from step 3. Give each argument separately.

Example: `<python> <checker> --shell posix`

- The checker does not change the computer. It needs Python 3.8 or newer.
- It shows the Python, pip and Garmin library versions, the virtual environment and the state of the login folder. It does not read the login.
- It tests the connection to Garmin only when the software is ready. Add `--offline` to skip this test.

Read `next_step` in the JSON output. Do the section with the same name in step 6. Use only the commands from `commands` in the same output. They have full paths and fit the terminal in `--shell`. See step 3 if your shell is different from the user's terminal. Do not type package versions yourself.

After each change, run the checker again. Use the same Python and options, unless the section tells you to use a different Python.

## 6. Next steps

### No Python

Say: "The garmin-connect skill needs Python 3.12 or newer. No compatible Python is installed on this computer."

Then give one action for the user's system:

- **Windows or macOS.** Say: "Install Python 3.12 or newer from https://www.python.org/downloads/. Reply here when the installation is complete."
- **Ubuntu.** Run `apt-cache policy python3`. This only reads. If the candidate version is 3.12 or newer, say: "Run this command in your terminal to install Python. `sudo` asks for your Ubuntu user password." Give `sudo apt install python3`. If the version is older, say: "This Ubuntu version does not provide Python 3.12 or newer. Upgrade Ubuntu, or install Python 3.12 or newer in a different way."
- **Other Linux systems.** Say: "Install Python 3.12 or newer with venv support. Reply here when it is complete."

Then say: "Open a new terminal window, so that it finds the new Python." Start again at step 4.

### python_too_old

This Python is older than 3.12. Do not use it. Try the next Python from step 4.

If the old Python is in the default virtual environment, run the checker with a newer Python and add `--alternate`. The checker then uses a new folder for the newer Python.

### use_default_environment

The default virtual environment exists. Run `commands.check_with_environment`. Use that Python from now on.

If that Python does not start, run the checker with the Python from step 4 and add `--alternate`.

### environment_conflict

The folder for the default virtual environment exists, but it does not work. Do not change or delete it.

Say: "The folder `<default_environment.path>` exists, but it is not a working virtual environment. I will not change it. I will use a new folder next to it."

Run the checker again with `--alternate`. If that also fails, ask the user which Python to use.

### install_venv_support

Ubuntu needs one more system package to make virtual environments. Run `apt-cache policy <venv.system_package>`. This only reads.

If the package exists, say: "Ubuntu needs the package `<venv.system_package>` to create virtual environments. Run this command in your terminal. `sudo` asks for your Ubuntu user password. Reply here when it is complete."

Give `commands.install_venv_support`. Then run the checker again. If the package does not exist, do repair_python.

### repair_python

This Python cannot make or repair a virtual environment. Try the next Python from step 4. If no Python works, do "No Python".

### create_environment

The `garminconnect` library is not installed for this Python.

Say: "The `garminconnect` library is not installed. I can create a virtual environment for it in `<default_environment.path>`. A virtual environment is a separate folder for Python packages. It does not affect other programs. Create it?"

- If the user says yes, run `commands.create_environment`. Then run `commands.check_with_environment`.
- If the user already has a virtual environment with the `garminconnect` library, run the checker with the Python of that environment.

### repair_pip

Say: "pip, the Python package installer, is missing from the virtual environment. I can reinstall it. This changes only the virtual environment. Reinstall pip?"

If the user says yes, run `commands.repair_pip`. Then run the checker again. If pip is still missing, do repair_python.

### install_library

Say: "Next, pip installs the `garminconnect` library into `<python.environment_path>`. pip downloads it from the Python Package Index (pypi.org). Install it?"

If the user says yes, run `commands.install_library`. Then run the checker again.

If the installation is successful but `garminconnect.usable` stays `false`, stop. Say: "The `garminconnect` library is installed, but Python cannot load it."

### check_shell

A folder path has characters that this terminal cannot use safely.

- If the user uses Command Prompt, say: "Command Prompt cannot safely use one of the folder paths. Open PowerShell and reply here." Then run the checker with `--shell powershell`.
- For other terminals, stop. Say: "A folder path contains characters that this terminal cannot use. The setup cannot continue in this terminal."

### check_permissions

The garmin-connect skill cannot write to the login folder.

Say: "The garmin-connect skill cannot write to `~/.garminconnect`. Your user account needs write access to this folder."

Do not change the permissions yourself. Do not open the files in the folder.

### network_blocked

The checker cannot connect to Garmin. See `network` in the output.

Say: "Garmin Connect is not reachable from here." Then give the possible causes:

- The computer has no internet connection.
- The agent runs in a sandbox that blocks the network. The user must allow `connectapi.garmin.com`, `diauth.garmin.com` and `sso.garmin.com`.
- A proxy, firewall or VPN blocks the connection. In this case, run the checker with `--offline`. The status command in "ready" then tests the real connection.

### sign_in

Say: "The setup is complete. The last step is a one-time sign-in to Garmin Connect. Run this command in your terminal. It asks for your Garmin email, password and, if enabled, a verification code. It saves a login token in `~/.garminconnect`. Reply here when it is complete."

Give `commands.sign_in`. Wait for the user. Then run the checker again.

### ready

The local checks passed. Run `commands.status`. It tests the real Garmin connection. It can also refresh the saved login. If the user asked only for a local check, stop here.

| Exit code | What to do |
|---|---|
| 0 | Say: "Garmin Connect access works." If there is a warning about the login folder, do check_permissions. |
| 3 | Run the checker again with the same Python. If the error occurs again, say: "The `garminconnect` library does not load in this Python." |
| 4 | Garmin did not accept the saved login. Make sure that the computer and the user are the same as at sign-in. Say: "Garmin Connect rejected the saved login. Sign in again with this command." Give `commands.sign_in_again`. |
| 5 | Say: "Garmin Connect is limiting requests. Try again later." Stop. |
| 6 | The login is busy, or the connection failed. Run the status command again one time, a little later. Do not sign in again. If it fails again, do network_blocked. |
| Other | Stop. Tell the user which step failed. |

### skill_missing

The garmin-connect skill is not next to this skill. Say: "The garmin-connect plugin is incomplete. Reinstall it."

## 7. Finish

- Use the Python that passed for all garmin-connect commands in this session.
- The calling application can keep local setup notes. Coach Claudio does this. Do not write machine paths into shared instruction files.
