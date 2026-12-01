#!/usr/bin/env python
from shutil import rmtree
from subprocess import run as _run
from pathlib import Path

"""Rudimentary tests for basic functionality"""

dev_dir = Path.cwd()  # Get current directory
if dev_dir.name != "development":  # Make sure its the dev directory
    subdir = dev_dir.joinpath("development")
    if subdir.exists():
        dev_dir = subdir
    else:
        raise FileNotFoundError("Can't find the development folder")

venv_dir = dev_dir.joinpath(".venv")

def run(args: list[str]):
    return _run(args, cwd=dev_dir, encoding="UTF-8", capture_output=True)

def _test_non_venv():
    proc = run(["python", "test_imports.py"])

    print(proc)

    assert proc.returncode == 1
    assert not proc.stdout
    assert "No module named 'urllib3'" in proc.stderr
    
    print("SUCCESS: non-venv fails as expected")

def _remove_old_venv():
    if venv_dir.exists():
        rmtree(venv_dir)
    assert not venv_dir.exists()

def _test_venv():
    proc = run([str(venv_dir.joinpath("bin/python")), "test_imports.py"])

    print(proc)
    
    assert proc.returncode == 0
    assert not proc.stderr
    assert proc.stdout == "<class 'function'>\n"
    
    print("SUCCESS: env succeeds as expected")


def test():
    _remove_old_venv()
    
    _test_non_venv()

    run(["python", "../create_venv.py"])

    _test_venv()

if __name__ == "__main__":
    test()



