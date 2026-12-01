#!/usr/bin/env python

from venv import create
from subprocess import run as _run
from pathlib import Path

VENV_DIR = Path(".venv")

def run(args: list[str]):
    cmd = _run(args, capture_output=True, encoding="UTF-8")

    print(cmd.stdout)
    print(cmd.stderr)


def main():
    virtualenv = create(env_dir=VENV_DIR, with_pip=True)

    if Path("requirements.txt").exists():
        run([f"{VENV_DIR.absolute()}/bin/pip", "install", "-r", "requirements.txt"])

    # Command list comes from pyython docs https://docs.python.org/3/library/venv.html#how-venvs-work
    # Licensed under the Zero Clause BSD License
    print(rf"""Virtualenv created! Activate it using one of the commands below:

    | Platform | Shell      | Command to activate virtual environment |
    | -------- | ---------- | --------------------------------------- |
    | POSIX    | bash/zsh   | $ source {VENV_DIR}/bin/activate             |
    | POSIX    | fish       | $ source {VENV_DIR}/bin/activate.fish        |
    | POSIX    | csh/tcsh   | $ source {VENV_DIR}/bin/activate.csh         |
    | POSIX    | pwsh       | $ {VENV_DIR}/bin/Activate.ps1                |
    | Windows  | cmd.exe    | C:\> {VENV_DIR}\Scripts\activate.bat         |
    | Windows  | PowerShell | PS C:\> {VENV_DIR}\Scripts\Activate.ps1      |

    """)

if __name__ == "__main__":
    main()

