---
name: garmin-connect-setup
description: Check and repair, step by step and in simple English, the computer setup that the garmin-connect skill needs. Checks Python, pip, the virtual environment, the Garmin library and the Garmin sign-in. Use before the first Garmin query on a computer, when the garmin-connect CLI cannot start or exits with code 3, or when the user asks how to set up or sign in.
license: MIT
metadata:
  version: "0.5.0"
---

# Garmin Connect setup

This skill is a recipe. Do the steps in order. The recipe finds a Python that can run the garmin-connect skill. If there is no such Python, it helps the user make one.

The recipe supports Windows, macOS and Ubuntu, including Ubuntu in WSL. Users of other Linux systems can usually do the setup themselves. Give them less help.

## 1. Talk to the user in simple English

The user is possibly not technical. Use these rules for all messages to the user.

- Write short sentences. Put one instruction in each sentence.
- Give one step at a time. Wait for the result before you give the next step.
- Before each command, say in one sentence what the command does.
- Explain a technical word the first time you use it. Use the table below.
- Put a command alone in a code block. Do not add a prompt symbol, `$` or `!`.
- When a step fails, say what failed and what to do next. Do not show long error text.
- Use the sentences after "Say" in this recipe. You can change them a little to fit the conversation.
- If the user only asks for the sign-in command and the software is ready, give only that command.

| Word | Explanation for the user |
|---|---|
| Python | The program that runs the Garmin tool. |
| Virtual environment | A private folder for the Garmin software. It does not change other programs. |
| pip | The tool that installs Python software. |
| Terminal | The window where you type commands. |
| Sign in | You connect the Garmin tool to your Garmin account one time. |

## 2. Rules

- You can run the checks in this recipe at any time. They do not change the computer.
- Ask before you make a virtual environment, repair pip or install software. Say what will change. Run the command only after the user says yes.
- The user runs installers, administrator commands (for example `sudo`) and the Garmin sign-in. Give the command. Do not run it yourself.
- Never install software into the system Python. Never use `sudo pip`, `pip install --user` or `--break-system-packages`.
- Never ask for the Garmin email, password or code. Never open, show, copy or move the login file. Do not show environment variables or long error text.
- The Garmin login is always in `~/.garminconnect/garmin_tokens.json`. This is in the home folder of the user who runs the tool. Windows and Ubuntu in WSL have different home folders. Use the same computer and the same user for sign-in and for queries.
- Your shell is not the user's terminal. Aliases from the user's terminal do not work in your shell. Always use full paths. Do not rely on an alias or on an activated virtual environment.
- If the same fix fails two times, stop. Tell the user which step failed.

## 3. Find the user's terminal

The commands for the user must fit their terminal. Find the terminal where the user types commands. If you are not sure, ask one question.

Say: "Which program do you type commands in: PowerShell, Command Prompt or Terminal?"

| User's terminal | Checker option |
|---|---|
| Windows PowerShell | `--shell powershell` |
| Windows Command Prompt | `--shell cmd` |
| macOS Terminal, Ubuntu or WSL | `--shell posix` |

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

Read `next_step` in the JSON output. Do the section with the same name in step 6. Use only the commands from `commands` in the same output. They have full paths and fit the user's terminal. Do not type package versions yourself.

After each change, run the checker again. Use the same Python and options, unless the section tells you to use a different Python.

## 6. Next steps

### No Python

Say: "I cannot find a Python on this computer that the Garmin tool can use. The tool needs Python 3.12 or newer."

Then give one action for the user's system:

- **Windows or macOS.** Say: "Please download Python from https://www.python.org/downloads/ and run the installer. Tell me when it is done."
- **Ubuntu.** Run `apt-cache policy python3`. This only reads. If the candidate version is 3.12 or newer, say: "Please run this command. It asks for your computer password. The password does not show when you type it." Give `sudo apt install python3`. If the version is older, say: "This Ubuntu version is too old for the Garmin tool. Please update Ubuntu, or install Python 3.12 or newer."
- **Other Linux systems.** Say: "Please install Python 3.12 or newer with venv support."

Then say: "When the installation is complete, close the terminal and open it again." Start again at step 4.

### python_too_old

This Python is older than 3.12. Do not use it. Try the next Python from step 4.

If the old Python is in the default virtual environment, run the checker with a newer Python and add `--alternate`. The checker then uses a new folder for the newer Python.

### use_default_environment

The default virtual environment exists. Run `commands.check_with_environment`. Use that Python from now on.

If that Python does not start, run the checker with the Python from step 4 and add `--alternate`.

### environment_conflict

The folder for the default virtual environment exists, but it does not work. Do not change or delete it.

Say: "There is an old Garmin software folder that does not work. I will not change it. I will use a new folder next to it."

Run the checker again with `--alternate`. If that also fails, ask the user which Python to use.

### install_venv_support

Ubuntu needs one more system package to make virtual environments. Run `apt-cache policy <venv.system_package>`. This only reads.

If the package exists, say: "Your computer needs one more package. Please run this command in your terminal. It asks for your computer password. The password does not show when you type it. Tell me when it is done."

Give `commands.install_venv_support`. Then run the checker again. If the package does not exist, do repair_python.

### repair_python

This Python cannot make or repair a virtual environment. Try the next Python from step 4. If no Python works, do "No Python".

### create_environment

The Garmin software is not installed for this Python.

Say: "The Garmin software is not installed yet. I want to make a virtual environment for it in `<default_environment.path>`. This is a private folder for the Garmin software. It does not change other programs. Can I make it?"

- If the user says yes, run `commands.create_environment`. Then run `commands.check_with_environment`.
- If the user has a different virtual environment for the Garmin software, run the checker with the Python of that environment.

### repair_pip

Say: "The installer tool (pip) is missing in the virtual environment. Can I repair it? This only changes the virtual environment."

If the user says yes, run `commands.repair_pip`. Then run the checker again. If pip is still missing, do repair_python.

### install_library

Say: "Now I need to install the Garmin software into `<python.environment_path>`. It downloads from the internet. Can I install it?"

If the user says yes, run `commands.install_library`. Then run the checker again.

If the installation is successful but `garminconnect.usable` stays `false`, stop. Say: "The Garmin software is installed, but it does not start."

### check_shell

A folder path has characters that this terminal cannot use safely.

- If the user uses Command Prompt, say: "Please open PowerShell for this setup. Tell me when it is open." Then run the checker with `--shell powershell`.
- For other terminals, stop. Say: "A folder name has unusual characters. The setup cannot continue in this terminal."

### check_permissions

The Garmin tool cannot write to the login folder.

Say: "The Garmin tool cannot save to the folder `.garminconnect` in your home folder. Please make sure that your user can write to this folder."

Do not change the permissions yourself. Do not open the files in the folder.

### network_blocked

The checker cannot connect to Garmin. See `network` in the output.

Say: "I cannot connect to Garmin from here." Then give the possible causes:

- The computer has no internet connection.
- The agent runs in a sandbox that blocks the network. The user must allow `connectapi.garmin.com`, `diauth.garmin.com` and `sso.garmin.com`.
- A proxy, firewall or VPN blocks the connection. In this case, run the checker with `--offline`. The status command in "ready" then tests the real connection.

### sign_in

Say: "The software is ready. Now you must sign in to Garmin one time. Please run this command in your own terminal. Type your Garmin email, password and code when it asks. I do not see them. Tell me when it is done."

Give `commands.sign_in`. Wait for the user. Then run the checker again.

### ready

The local checks passed. Run `commands.status`. It tests the real Garmin connection. It can also refresh the saved login. If the user asked only for a local check, stop here.

| Exit code | What to do |
|---|---|
| 0 | Say: "Garmin access works." If there is a warning about the login folder, do check_permissions. |
| 3 | Run the checker again with the same Python. If the error occurs again, say: "The Garmin software does not start." |
| 4 | Garmin did not accept the saved login. Make sure that the computer and the user are the same as at sign-in. Say: "Garmin did not accept the saved sign-in. Please sign in again with this command." Give `commands.sign_in_again`. |
| 5 | Say: "Garmin received too many requests. Please try again later." Stop. |
| 6 | The login is busy, or the connection failed. Run the status command again one time, a little later. Do not sign in again. If it fails again, do network_blocked. |
| Other | Stop. Tell the user which step failed. |

### skill_missing

The garmin-connect skill is not next to this skill. Say: "The Garmin skill is not installed completely. Please install the garmin-connect plugin again."

## 7. Finish

- Use the Python that passed for all garmin-connect commands in this session.
- The calling application can keep local setup notes. Coach Claudio does this. Do not write machine paths into shared instruction files.
