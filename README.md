# create_venv.py
A cross-platform, beginner friendly venv creator

- Only requires Python to be installed (no more external tools)
- Simple usage: `python create_venv.py` (no more `python -m venv .venv`)
- Creates a venv in the same standard spot for every user at `.venv` (no more inconsistent setups)
- Runs on any OS/Shell (no more setup_venv.sh that basically runs only on bash)
- If there is a `requirement.txt` file in your cwd, automatically installs them (no more `pip install -r requirements.txt` step)
- Shows how to activate the venv on any OS/Shell (no more looking in docs how to)
- Small & easy to customise script

## Discussions
### Why?
In your contributing docs, you have to tell people both the python command to create a new venv (`python -m venv .venv`) AND how to activate it dependant on their shell/OS of choice. You could use a tool like UV, but that requires contributors to install another program. create_venv.py sidesteps these problems.

