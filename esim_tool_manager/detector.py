"""Tool detection utilities."""

import shutil
import subprocess
import platform
from typing import Dict, List

# Provide a small default set of tools relevant to eSIM / electronics workflows
DEFAULT_TOOLS = {
    "kicad": {"exe_names": ["kicad", "kicad-cli", "eeschema", "pcbnew"]},
    "ngspice": {"exe_names": ["ngspice"]},
    "gerbv": {"exe_names": ["gerbv"]},
}


def _try_get_version(exe: str) -> str:
    """Try common flags to get an executable version string."""
    flags = ["--version", "-v", "-V"]
    for flag in flags:
        try:
            p = subprocess.run([exe, flag], capture_output=True, text=True, timeout=5)
            out = (p.stdout or p.stderr or "").strip()
            if out:
                first = out.splitlines()[0]
                return first
        except FileNotFoundError:
            return ""
        except Exception:
            continue
    return ""


def detect_tool(exe_names: List[str]) -> Dict:
    """Return {found:bool, path: Optional[str], version: Optional[str]}"""
    for name in exe_names:
        path = shutil.which(name)
        if path:
            version = _try_get_version(name) or None
            return {"found": True, "path": path, "version": version}
    return {"found": False}


def detect_tools(wanted: List[str]) -> Dict[str, Dict]:
    results = {}
    for name in wanted:
        meta = DEFAULT_TOOLS.get(name, {"exe_names": [name]})
        info = detect_tool(meta.get("exe_names", [name]))
        results[name] = info
    return results
