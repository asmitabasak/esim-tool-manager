"""Installer helpers: suggest commands and attempt to run them using common package managers.

This is a lightweight prototype that supports apt (Debian/Ubuntu), brew (macOS/Homebrew), and choco (Windows Chocolatey).
"""

import platform
import shutil
import subprocess
from typing import Tuple

PACKAGE_MAP = {
    "kicad": "kicad",
    "ngspice": "ngspice",
    "gerbv": "gerbv",
}


def detect_pkg_manager():
    system = platform.system()
    if shutil.which("apt"):
        return "apt"
    if shutil.which("brew"):
        return "brew"
    if shutil.which("choco"):
        return "choco"
    # fallback guesses
    if system == "Darwin":
        return "brew"
    if system == "Windows":
        return "choco"
    return None


def suggest_install_command(tool: str) -> str:
    pkg = PACKAGE_MAP.get(tool, tool)
    pm = detect_pkg_manager()
    if pm == "apt":
        return f"sudo apt update && sudo apt install -y {pkg}"
    if pm == "brew":
        return f"brew install {pkg}"
    if pm == "choco":
        return f"choco install -y {pkg}"
    # generic
    return f"Install {pkg} using your OS package manager"


def install_tool(tool: str, assume_yes: bool = False) -> Tuple[bool, str]:
    """Attempt to install the given tool using detected package manager.
    Returns (ok, output_or_error_message).
    This will CALL system package manager commands; use with caution.
    """
    pm = detect_pkg_manager()
    if not pm:
        return False, "No supported package manager detected on this system"
    cmd = None
    pkg = PACKAGE_MAP.get(tool, tool)
    if pm == "apt":
        cmd = ["/bin/sh", "-c", f"sudo apt update && sudo apt install -y {pkg}"]
    elif pm == "brew":
        cmd = ["brew", "install", pkg]
    elif pm == "choco":
        cmd = ["choco", "install", "-y", pkg]
    else:
        return False, "Unsupported package manager"

    try:
        p = subprocess.run(cmd, capture_output=True, text=True)
        out = (p.stdout or "") + "\n" + (p.stderr or "")
        ok = p.returncode == 0
        return ok, out
    except Exception as e:
        return False, str(e)
