# Contributing to Voice Lab

Start with a small reproducible problem. Include the engine, GPU count, language, failing cell, expected result and actual result. Remove usernames, share links, secrets, personal scripts and recordings from logs. Report sensitive issues privately to the maintainer.

Keep changes focused. Clear outputs and execution counts before committing the notebook. Review the full diff, including metadata. Local Git ignores cannot remove secrets embedded inside notebooks.

Run `python -m unittest discover -s tests -v`. For runtime changes, report which of these checks you actually ran in a private Kaggle session.

- Generate a single English section with each available engine using an authorized recording.
- Run two distinct lines on two GPUs. Confirm order, pause length and per-worker counts. Repeat on one GPU.
- Export a project, clear it, verify the session backup is gone, then restore from your downloaded copy.
- Confirm the share link requires authentication. Stop the session and remove test outputs.

Do not attach voice samples or project archives to issues. Discuss licensing with the maintainer before submitting third-party code.
