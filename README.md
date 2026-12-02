# test-autonomous-chat

Synthetic domain formatter CLI for the Chat-first offline recovery pilot. No production data or deployment.

Python 3.11+ on Linux; target Chat CPython 3.13.5. Install the exact runtime dependency from requirements.lock into an isolated environment. The pilot ZIP provides a wheelhouse and offline restore.

Commands from the repository root with the selected environment's Python:

- `python domain.py ' BÜCHER.Example '` → `xn--bcher-kva.example`
- `python domain.py --version`
- `python -m unittest discover -s tests -v`

Relative domain names only; invalid inputs exit 2. No network requests. Story #1 tracks the fresh-chat recovery pilot.
