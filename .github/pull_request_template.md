---
name: "Add eSIM tool manager prototype"
about: "Adds a prototype Python CLI to detect, check, and install external tools used in eSIM workflows"
labels:
  - enhancement
assignees: []

---

This PR adds a small Python package and command-line interface that serves as a prototype for managing external tools used in eSIM/electronics workflows (examples: kicad, ngspice, gerbv).

Summary of changes
- New package `esim_tool_manager/` with modules:
  - `cli.py` — main CLI and subcommands (list, check, install, configure)
  - `detector.py` — detect tools on PATH and attempt to extract versions
  - `installers.py` — suggest and optionally run installation commands for apt/brew/choco
  - `__main__.py`, `manager.py`, and `__init__.py`
- `README.md` describing usage and safety notes
- `requirements.txt` (minimal)

Why this change
- Provides a starting point for reproducible workflows that depend on external tools
- Makes it easier for users to identify missing dependencies and get install instructions or automated installs

Notes and limitations
- Prototype only: limited set of tools and package managers supported
- Installer runs system package managers and may require elevated privileges
- Version detection is heuristic

Testing
- Manual: run `python -m esim_tool_manager list` and `python -m esim_tool_manager check`

Next steps
- Add unit tests and CI
- Expand supported tools and package managers
- Add JSON output mode for automation
