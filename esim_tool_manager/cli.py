 """
CLI implementation for the eSim Automated Tool Manager.
"""

import argparse
import json
import os
import sys
from datetime import datetime

from .detector import detect_tools, DEFAULT_TOOLS
from .installers import install_tool, suggest_install_command
from .report_generator import generate_report
from .logger import log_report


def print_banner():
    print("=" * 60)
    print("           eSim Automated Tool Manager")
    print("=" * 60)
    print(f"Date & Time : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()


def main(argv=None):

    print_banner()

    parser = argparse.ArgumentParser(
        prog="esim-tool-manager",
        description="Manage and verify external tools required for eSim."
    )

    sub = parser.add_subparsers(dest="cmd")

    # List
    p_list = sub.add_parser(
        "list",
        help="List installed tools and their status"
    )
    p_list.add_argument(
        "--tools",
        nargs="*",
        default=[],
        help="Tools to list (default: all)"
    )

    # Check
    p_check = sub.add_parser(
        "check",
        help="Check tool versions"
    )
    p_check.add_argument(
        "tools",
        nargs="*",
        help="Tools to check (default: all)"
    )

    # Install
    p_install = sub.add_parser(
        "install",
        help="Install or suggest installation commands"
    )

    p_install.add_argument(
        "tools",
        nargs="*",
        help="Tools to install"
    )

    p_install.add_argument(
        "--dry-run",
        action="store_true",
        help="Show installation commands only"
    )

    p_install.add_argument(
        "--yes",
        action="store_true",
        help="Automatically confirm installation"
    )

    # Configure
    p_config = sub.add_parser(
        "configure",
        help="Configure tool path"
    )

    p_config.add_argument("tool")
    p_config.add_argument("--path")

    # Report
    sub.add_parser(
        "report",
        help="Generate a complete system report"
    )

    args = parser.parse_args(argv)

    tools = list(DEFAULT_TOOLS.keys())

    if args.cmd is None:
        parser.print_help()
        return 1

    # LIST
    if args.cmd == "list":

        wanted = args.tools or tools
        detected = detect_tools(wanted)

        print("\nInstalled Tool Status\n")

        for name, info in detected.items():

            print("-" * 50)
            print(f"Tool      : {name}")
            print(f"Status    : {info['status']}")
            print(f"Version   : {info.get('version') or 'Unknown'}")
            print(f"Path      : {info.get('path') or '-'}")
            print(f"Checked At: {info['checked_at']}")

        return 0

    # CHECK
    if args.cmd == "check":

        wanted = args.tools or tools
        detected = detect_tools(wanted)

        missing = []

        for name, info in detected.items():

            print("-" * 50)

            if info["found"]:

                print(f"Tool      : {name}")
                print("Status    : Installed")
                print(f"Version   : {info['version']}")
                print(f"Location  : {info['path']}")

            else:

                print(f"Tool      : {name}")
                print("Status    : Not Installed")
                missing.append(name)

        if missing:

            print("\nSuggested Installation Commands\n")

            for tool in missing:
                print(f"{tool} -> {suggest_install_command(tool)}")

        return 0

    # INSTALL
    if args.cmd == "install":

        wanted = args.tools or tools

        for tool in wanted:

            if args.dry_run:
                print(f"{tool}")
                print(suggest_install_command(tool))
                continue

            print(f"\nInstalling {tool}...\n")

            success, output = install_tool(
                tool,
                assume_yes=args.yes
            )

            if success:
                print("Installation Completed.")
            else:
                print("Installation Failed or Unsupported.")

            print(output)

        return 0

    # CONFIGURE
    if args.cmd == "configure":

        if not args.path:
            print("Please provide --path")
            return 2

        config = {
            "tool": args.tool,
            "path": args.path
        }

        config_file = os.path.expanduser(
            "~/.esim_tool_manager_config.json"
        )

        with open(config_file, "w") as file:
            json.dump(config, file, indent=4)

        print(f"\nConfiguration saved to:\n{config_file}")

        return 0

    # REPORT
    if args.cmd == "report":

        report_file = generate_report()
        log_report()

        print("\n" + "=" * 60)
        print("Report Generated Successfully")
        print("=" * 60)
        print(f"Report saved as: {report_file}")

        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
