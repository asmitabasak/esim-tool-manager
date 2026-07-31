# eSIM Tool Manager (prototype)

A small Python prototype CLI to detect, check, configure, and (optionally) install external tools commonly used by eSIM workflows (examples: kicad, ngspice, gerbv).

Features
- Detect installed tools and report executable path and version
- Identify missing dependencies and suggest install commands for common package managers (apt, brew, choco)
- Simple command-line interface with subcommands: check, list, install, configure

Usage

Install (optional) and run as a script:

python -m esim_tool_manager

Examples:

# list known tools and status
python -m esim_tool_manager list

# check specific tools
python -m esim_tool_manager check kicad ngspice

# show suggested install command for a tool (dry-run)
python -m esim_tool_manager install kicad --dry-run

# attempt installation (will call system package manager and may require sudo)
python -m esim_tool_manager install kicad --yes


Note: This is a prototype. Installation commands are suggested or executed using system package managers and may require elevated privileges. Use at your own discretion.
