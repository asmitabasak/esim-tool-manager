"""CLI implementation for the prototype tool manager."""

import argparse
import sys
from .detector import detect_tools, DEFAULT_TOOLS
from .installers import install_tool, suggest_install_command


def main(argv=None):
    parser = argparse.ArgumentParser(prog="esim-tool-manager", description="Prototype tool manager for eSIM external tools")
    sub = parser.add_subparsers(dest="cmd")

    p_list = sub.add_parser("list", help="List known tools and their detection status")
    p_list.add_argument("--tools", nargs="*", help="Tools to list (default: all)", default=[])

    p_check = sub.add_parser("check", help="Check tools and print versions")
    p_check.add_argument("tools", nargs="*", help="Tools to check (default: all)")

    p_install = sub.add_parser("install", help="Install or suggest install commands for tools")
    p_install.add_argument("tools", nargs="*", help="Tools to install (default: all)")
    p_install.add_argument("--dry-run", action="store_true", help="Only show the commands, do not execute")
    p_install.add_argument("--yes", action="store_true", help="Automatically say yes to prompts and attempt install")

    p_config = sub.add_parser("configure", help="Configure tool paths or settings")
    p_config.add_argument("tool", help="Tool to configure")
    p_config.add_argument("--path", help="Explicit path to the tool executable")

    args = parser.parse_args(argv)
    tools = list(DEFAULT_TOOLS.keys())

    if args.cmd is None:
        parser.print_help()
        return 1

    if args.cmd == "list":
        wanted = args.tools or tools
        detected = detect_tools(wanted)
        for name, info in detected.items():
            status = "OK" if info["found"] else "MISSING"
            ver = info.get("version") or "-"
            path = info.get("path") or "-"
            print(f"{name}: {status}\tpath={path}\tversion={ver}")
        return 0

    if args.cmd == "check":
        wanted = args.tools or tools
        detected = detect_tools(wanted)
        missing = [n for n, v in detected.items() if not v["found"]]
        for name, info in detected.items():
            if info["found"]:
                print(f"{name}: found at {info['path']}, version: {info.get('version','unknown')}")
            else:
                print(f"{name}: NOT FOUND")
        if missing:
            print("\nMissing tools:")
            for n in missing:
                print(f" - {n}: try -> {suggest_install_command(n)}")
        return 0

    if args.cmd == "install":
        wanted = args.tools or tools
        for name in wanted:
            if args.dry_run:
                print(f"[dry-run] {name}: {suggest_install_command(name)}")
                continue
            print(f"Installing {name}...")
            ok, out = install_tool(name, assume_yes=args.yes)
            if ok:
                print(f"Installed {name} (exit)\n{out}")
            else:
                print(f"Install attempt failed or not supported: {out}")
        return 0

    if args.cmd == "configure":
        # Very small configure prototype: write down a path to a local config file
        import json
        config_file = "~/.esim_tool_manager_config.json"
        path = args.path
        if not path:
            print("Provide --path to set the executable path")
            return 2
        cfg = {"tool": args.tool, "path": path}
        expanded = os.path.expanduser(config_file)
        with open(expanded, "w") as f:
            json.dump(cfg, f, indent=2)
        print(f"Wrote config to {expanded}")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
