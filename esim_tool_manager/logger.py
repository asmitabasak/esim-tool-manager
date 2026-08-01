"""
Logger Module

Stores all actions performed by the eSim Automated Tool Manager.
"""

from datetime import datetime


LOG_FILE = "tool_manager.log"


def write_log(message):
    """Write a log entry."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {message}\n")


def log_tool_check(tool, status):
    """Log tool check."""

    write_log(f"Tool: {tool} | Status: {status}")


def log_installation(tool, result):
    """Log installation attempt."""

    write_log(f"Installation -> {tool} : {result}")


def log_report():
    """Log report generation."""

    write_log("System report generated.")