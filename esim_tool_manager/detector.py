"""Tool detection utilities."""
"""
Detector Module

This module detects whether the required tools for eSim
are installed on the host system. It also retrieves
their installation path, version, operating system,
and the time the check was performed.
"""

import shutil
import subprocess
import platform
from datetime import datetime
from typing import Dict, List

# Supported tools
DEFAULT_TOOLS = {
    "python": {"exe_names": ["python", "python3"]},
    "git": {"exe_names": ["git"]},
    "kicad": {"exe_names": ["kicad", "kicad-cli", "eeschema", "pcbnew"]},
    "ngspice": {"exe_names": ["ngspice"]},
    "gerbv": {"exe_names": ["gerbv"]},
}


def get_operating_system():
    """Return the current operating system."""
    return platform.system()


def get_current_time():
    """Return current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _try_get_version(exe: str) -> str:
    """Try common flags to obtain the version string."""

    flags = ["--version", "-v", "-V"]

    for flag in flags:
        try:
            process = subprocess.run(
                [exe, flag],
                capture_output=True,
                text=True,
                timeout=5
            )

            output = (process.stdout or process.stderr).strip()

            if output:
                return output.splitlines()[0]

        except FileNotFoundError:
            return ""

        except Exception:
            continue

    return ""


def detect_tool(exe_names: List[str]) -> Dict:
    """
    Detect a single tool.

    Returns:
        found
        status
        path
        version
        operating_system
        checked_at
    """

    for exe in exe_names:

        path = shutil.which(exe)

        if path:

            version = _try_get_version(exe)

            return {
                "found": True,
                "status": "Installed",
                "path": path,
                "version": version if version else "Unknown",
                "operating_system": get_operating_system(),
                "checked_at": get_current_time()
            }

    return {
        "found": False,
        "status": "Not Installed",
        "path": None,
        "version": None,
        "operating_system": get_operating_system(),
        "checked_at": get_current_time()
    }


def detect_tools(wanted: List[str]) -> Dict[str, Dict]:
    """
    Detect multiple tools.
    """

    results = {}

    for tool in wanted:

        metadata = DEFAULT_TOOLS.get(
            tool,
            {"exe_names": [tool]}
        )

        results[tool] = detect_tool(metadata["exe_names"])

    return results