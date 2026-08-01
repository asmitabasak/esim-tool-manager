"""
Report Generator Module

Generates a system report for the eSim Automated Tool Manager.
"""

from datetime import datetime
from .manager import ToolManager


REPORT_FILE = "system_report.txt"


def generate_report():
    """Generate a system report."""

    manager = ToolManager()
    summary = manager.generate_summary()

    with open(REPORT_FILE, "w", encoding="utf-8") as report:

        report.write("=" * 60 + "\n")
        report.write("eSim Automated Tool Manager Report\n")
        report.write("=" * 60 + "\n\n")

        report.write(
            f"Generated On : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        )

        report.write("Tool Status\n")
        report.write("-" * 60 + "\n")

        for tool, info in summary["details"].items():

            report.write(
                f"{tool:<12} : {info['status']}\n"
            )

            if info["found"]:
                report.write(
                    f"Version      : {info['version']}\n"
                )
                report.write(
                    f"Location     : {info['path']}\n"
                )

            report.write("\n")

        report.write("-" * 60 + "\n")
        report.write(f"Total Tools : {summary['total_tools']}\n")
        report.write(f"Installed   : {summary['installed']}\n")
        report.write(f"Missing     : {summary['missing']}\n")

    return REPORT_FILE