"""
Installer Module

Provides installation suggestions and installation support
for tools required by the eSim environment.
"""

import platform
import shutil
import subprocess
from typing import Tuple

PACKAGE_MAP = {
    "python": "python",
    "git": "git",
    "kicad": "kicad",
    "ngspice": "ngspice",
    "gerbv": "gerbv",
}


def detect_package_manager():
    """Detect available package manager."""

    if shutil.which("winget"):
        return "winget"

    if shutil.which("apt"):
        return "apt"

    if shutil.which("brew"):
        return "brew"

    if shutil.which("choco"):
        return "choco"

    system = platform.system()

    if system == "Windows":
        return "winget"

    if system == "Darwin":
        return "brew"

    if system == "Linux":
        return "apt"

    return None


def suggest_install_command(tool: str) -> str:
    """Return the recommended installation command."""

    package = PACKAGE_MAP.get(tool, tool)

    manager = detect_package_manager()

    if manager == "winget":
        return f"winget install {package}"

    if manager == "apt":
        return f"sudo apt update && sudo apt install -y {package}"

    if manager == "brew":
        return f"brew install {package}"

    if manager == "choco":
        return f"choco install -y {package}"

    return f"Install {package} manually."


def install_tool(tool: str, assume_yes=False) -> Tuple[bool, str]:
    """
    Install a tool using the detected package manager.

    Returns:
        (success, output)
    """

    package = PACKAGE_MAP.get(tool, tool)

    manager = detect_package_manager()

    if manager is None:
        return False, "No supported package manager detected."

    if manager == "winget":
        command = ["winget", "install", package]

    elif manager == "apt":
        command = [
            "/bin/sh",
            "-c",
            f"sudo apt update && sudo apt install -y {package}"
        ]

    elif manager == "brew":
        command = ["brew", "install", package]

    elif manager == "choco":
        command = ["choco", "install", "-y", package]

    else:
        return False, "Unsupported package manager."

    try:

        process = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        output = (process.stdout or "") + (process.stderr or "")

        return process.returncode == 0, output

    except Exception as error:

        return False, str(error)