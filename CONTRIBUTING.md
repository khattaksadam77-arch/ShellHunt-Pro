# Contributing

Thanks for considering a contribution to ShellHunt-Pro.

## Development setup

Python 3.10+ is required. The core scanner uses the Python standard library. For GUI work:

```bash
python -m pip install -r requirements-gui.txt
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Contribution expectations

- Keep scanning read-only and never execute scanned content.
- Add or update tests for scanner, reporting and GUI behavior.
- Keep the CLI usable without PySide6.
- Validate custom rule inputs and handle malformed files safely.
- Document new options and user-visible behavior in README.md and USER_GUIDE.md.
- Avoid claiming a detection is definitive; describe it as an indicator.
- Keep version strings synchronized when preparing a release.

## Pull requests

Use a focused branch and provide a concise summary, rationale, tests run, supported Python versions and any user-facing documentation changes. Never include real malware samples, secrets, credentials or private customer data in test fixtures.

## Licensing and ownership

The ShellHunt-Pro project is distributed under the MIT License; see the root `LICENSE` file. Before submitting a contribution, ensure you have the right to submit the code and that it does not contain third-party material, secrets, or code copied without permission. By submitting a pull request for inclusion in this project, you confirm that you have the necessary rights to contribute the work for distribution under the project's MIT License. You retain copyright in your original contribution; the project license grants downstream users the permissions stated in the MIT License. Third-party dependencies remain under their own licenses.
