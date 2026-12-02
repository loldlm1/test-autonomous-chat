# Application instructions

Synthetic CLI recovery pilot only. Owner approved chat-sequential for this app and requested live pilot step 2. Follow the vigente approved ENGINEERING_PLAYBOOK.md in Project Sources and Connector-first local sandbox execution. Global .codex references are read-only. One Story/PR, sequential self-review, exact SHA evidence; no GitHub Actions, merge or deployment without separate authorization.

Read Story #1 and its open PR before edits; preserve local work, the immutable review baseline, approvals and the original uploaded application ZIP. For fresh-chat recovery follow Playbook sections 8.4 and 10; test the current PR head, not just the ZIP revision. Use the existing PR for evidence. Commands: from the root, `python -m unittest discover -s tests -v` and `python domain.py --version`, using the isolated restored environment. Runtime lock: requirements.lock. VERSION is canonical. No UI, database or hosting.
