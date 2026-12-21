"""Read-only setup check. Python 3.8+. No installs, login or token reads."""
import argparse
import importlib.metadata
import importlib.util
import json
import os
import platform
import re
import shlex
import socket
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL_DIR = HERE.parent.parent / "garmin-connect"
CLI = SKILL_DIR / "tools" / "garmin_query.py"
REQUIREMENTS = SKILL_DIR / "requirements.txt"
MINIMUM_PYTHON = (3, 12)
API = "connectapi.garmin.com"
REFRESH = "diauth.garmin.com"
SSO = "sso.garmin.com"


def library_requirement():
    if REQUIREMENTS.is_file():
        for line in REQUIREMENTS.read_text(encoding="utf-8").splitlines():
            match = re.fullmatch(r"garminconnect\s*>=([\d.]+),\s*<([\d.]+)",
                                 line.partition("#")[0].strip())
            if match:
                return match.groups()
    return None


def version_tuple(text):
    return tuple(int(part) for part in text.split(".")) + (0,) * (3 - len(text.split(".")))


def package_version(name):
    try:
        version = importlib.metadata.version(name)
    except (importlib.metadata.PackageNotFoundError, OSError, ValueError):
        return None
    if version and re.fullmatch(r"[0-9][0-9a-zA-Z.+_-]{0,63}", version):
        return version
    return None


def probe(*arguments):
    """Check that the selected interpreter can load the package. Discard its output."""
    try:
        result = subprocess.run(
            [sys.executable, "-B", *arguments], stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=15,
        )
        return result.returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def installed_library(bounds):
    version = package_version("garminconnect")
    # The bundled requirements specify stable releases within a half-open interval.
    stable = version and re.fullmatch(r"\d+\.\d+(?:\.\d+)?", version)
    ok = bool(bounds and stable and
              version_tuple(bounds[0]) <= version_tuple(version) < version_tuple(bounds[1]))
    usable = ok and probe("-c", "from garminconnect import Garmin; import curl_cffi")
    return {"installed": bool(version), "version": version, "version_ok": ok,
            "usable": usable, "required": ">={},<{}".format(*bounds) if bounds else None}


def system_info(shell):
    system = platform.system()
    release = platform.release()
    distro = ""
    if system == "Linux":
        try:
            for line in Path("/etc/os-release").read_text(encoding="utf-8").splitlines():
                if line.startswith("ID="):
                    distro = line[3:].strip("\"'").lower()
        except OSError:
            pass
    return {"os": system, "release": release, "distribution": distro, "shell": shell,
            "wsl": system == "Linux" and "microsoft" in release.lower()}


def default_environment(alternate):
    name = ".garminconnect-venv"
    if alternate:
        name += "-{}.{}".format(*sys.version_info[:2])
    folder = Path.home() / name
    python = folder / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    return {"path": str(folder), "python": str(python), "exists": python.is_file(),
            "occupied": folder.exists() or folder.is_symlink(),
            "in_use": Path(sys.prefix).resolve() == folder.resolve()}


def token_folder():
    folder = Path.home() / ".garminconnect"
    token = folder / "garmin_tokens.json"
    exists = folder.is_dir()
    writable = os.access(folder if exists else folder.parent, os.W_OK | os.X_OK)
    if folder.is_symlink() or token.is_symlink() or (folder.exists() and not exists):
        writable = False
    if token.exists():
        writable = writable and token.is_file() and os.access(token, os.W_OK)
    return {"exists": exists, "login_saved": token.is_file(), "writable": writable}


def network(saved):
    results = {}
    for host in (API, REFRESH) if saved else (API, SSO):
        try:
            socket.create_connection((host, 443), timeout=5).close()
            results[host] = "ok"
        except OSError as error:
            results[host] = type(error).__name__
    return results


def command(args, shell):
    """Render a single command for the user's interactive terminal."""
    parts = [str(arg) for arg in args]
    if any(any(c in part for c in "\r\n\0") for part in parts):
        raise ValueError("Invalid path")
    if shell == "posix":
        return shlex.join(parts)
    if shell == "powershell":
        return "& " + " ".join("'" + part.replace("'", "''") + "'" for part in parts)
    # cmd.exe expands these even inside quotes. Switch shells instead of guessing.
    if any(any(c in part for c in '%!"') for part in parts):
        raise ValueError("Unsupported Command Prompt path")
    return " ".join('"' + part + '"' for part in parts)


def decide(report):
    py = report["python"]
    lib = report["garminconnect"]
    env = report["default_environment"]
    venv = report["venv"]
    if not report["skill"]["found"]:
        return "skill_missing"
    if not py["version_ok"]:
        return "python_too_old"
    if not lib["usable"]:
        if py["in_virtual_environment"]:
            if py["pip_available"]:
                return "install_library"
            if venv["ensurepip"]:
                return "repair_pip"
        else:
            if env["exists"] and not env["in_use"]:
                return "use_default_environment"
            if env["occupied"]:
                return "environment_conflict"
            if venv["available"]:
                return "create_environment"
        return "install_venv_support" if venv["system_package"] else "repair_python"
    if not report["token_folder"]["writable"]:
        return "check_permissions"
    if any(result != "ok" for result in report["network"].values()):
        return "network_blocked"
    return "ready" if report["token_folder"]["login_saved"] else "sign_in"


def commands(report, alternate):
    step = report["next_step"]
    env = report["default_environment"]
    shell = report["system"]["shell"]
    py = report["python"]["executable"]
    result = {}
    if step in ("use_default_environment", "create_environment"):
        if step == "create_environment":
            result[step] = [py, "-m", "venv", env["path"]]
        check = [env["python"], Path(__file__).resolve(), "--shell", shell]
        if alternate:
            check.append("--alternate")
        result["check_with_environment"] = check
    elif step == "install_venv_support":
        result[step] = ["sudo", "apt", "install", report["venv"]["system_package"]]
    elif step == "repair_pip":
        result[step] = [py, "-m", "ensurepip", "--upgrade"]
    elif step == "install_library":
        result[step] = [py, "-m", "pip", "--require-virtualenv", "install", "-r", REQUIREMENTS]
    elif step == "sign_in":
        result[step] = [py, CLI, "login"]
    elif step == "ready":
        result["status"] = [py, CLI, "status"]
        result["sign_in_again"] = [py, CLI, "login", "--replace"]
    return {key: command(value, shell) for key, value in result.items()}


def inspect_environment(shell, alternate=False, offline=False):
    system = system_info(shell)
    bounds = library_requirement()
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    ensurepip = importlib.util.find_spec("ensurepip") is not None
    available = ensurepip and importlib.util.find_spec("venv") is not None
    ubuntu = system["distribution"] == "ubuntu"
    pip = package_version("pip")
    report = {
        "system": system,
        "python": {
            "executable": sys.executable,
            "version": platform.python_version(),
            "version_ok": sys.version_info[:2] >= MINIMUM_PYTHON,
            "minimum": ".".join(map(str, MINIMUM_PYTHON)),
            "in_virtual_environment": in_venv,
            "environment_path": sys.prefix if in_venv else None,
            "pip_version": pip,
            "pip_available": bool(pip and probe("-m", "pip", "--version")),
        },
        "garminconnect": installed_library(bounds),
        "venv": {
            "available": available, "ensurepip": ensurepip,
            "system_package": ("python{}.{}-venv".format(*sys.version_info[:2])
                               if ubuntu and not available else None),
        },
        "skill": {"found": CLI.is_file() and bool(bounds),
                  "cli": str(CLI), "requirements": str(REQUIREMENTS)},
        "default_environment": default_environment(alternate),
        "token_folder": token_folder(),
        "network": {},
    }
    if not offline and decide(report) in ("ready", "sign_in"):
        report["network"] = network(report["token_folder"]["login_saved"])
    report["next_step"] = decide(report)
    try:
        report["commands"] = commands(report, alternate)
    except ValueError:
        report["next_step"] = "check_shell"
        report["commands"] = {}
    return report


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, "Invalid setup arguments. See --help.\n")


def main(argv=None):
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--shell", choices=("cmd", "powershell", "posix"),
                        default="powershell" if os.name == "nt" else "posix")
    parser.add_argument("--alternate", action="store_true", help="Use a version-specific new folder.")
    parser.add_argument("--offline", action="store_true", help="Skip Garmin connectivity checks.")
    args = parser.parse_args(argv)
    report = inspect_environment(args.shell, args.alternate, args.offline)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
