"""
Manager Module

Coordinates the core operations of the eSim Automated Tool Manager.
"""

from .detector import detect_tools, DEFAULT_TOOLS
from .installers import suggest_install_command


class ToolManager:
    """Main manager class for handling eSim tools."""

    def __init__(self):
        self.tools = list(DEFAULT_TOOLS.keys())

    def check_all_tools(self):
        """Return detection results for all supported tools."""
        return detect_tools(self.tools)

    def check_selected_tools(self, tools):
        """Return detection results for selected tools."""
        return detect_tools(tools)

    def get_missing_tools(self):
        """Return a list of missing tools."""
        detected = detect_tools(self.tools)

        missing = []

        for tool, info in detected.items():
            if not info["found"]:
                missing.append(tool)

        return missing

    def installation_suggestions(self):
        """Return suggested installation commands."""
        suggestions = {}

        for tool in self.get_missing_tools():
            suggestions[tool] = suggest_install_command(tool)

        return suggestions

    def generate_summary(self):
        """Generate a summary of the current system."""

        detected = detect_tools(self.tools)

        installed = 0
        missing = 0

        for info in detected.values():
            if info["found"]:
                installed += 1
            else:
                missing += 1

        return {
            "total_tools": len(self.tools),
            "installed": installed,
            "missing": missing,
            "details": detected
        }