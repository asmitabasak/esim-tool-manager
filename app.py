#!/usr/bin/env python3
"""
Flask web dashboard for the eSim Automated Tool Manager.

This is an alternative front-end to the Streamlit version, using only
Flask + vanilla HTML/CSS/JS. It reuses the existing, unmodified
esim_tool_manager package (detector, installers, manager, logger,
report_generator) exactly like the CLI does - this file only adds
HTTP routes and JSON responses around that logic.

Run with:
    pip install flask
    python app.py
Then open http://127.0.0.1:5000
"""

import json
import os
import sys

from flask import Flask, jsonify, request, render_template, send_file

from esim_tool_manager.detector import detect_tools, DEFAULT_TOOLS
from esim_tool_manager.installers import (
    install_tool,
    suggest_install_command,
    detect_package_manager,
)
from esim_tool_manager.manager import ToolManager
from esim_tool_manager.report_generator import generate_report, REPORT_FILE
from esim_tool_manager.logger import (
    write_log,
    log_tool_check,
    log_installation,
    log_report,
    LOG_FILE,
)

app = Flask(__name__)

CONFIG_FILE = os.path.expanduser("~/.esim_tool_manager_config.json")
ALL_TOOLS = list(DEFAULT_TOOLS.keys())


@app.route("/")
def index():
    return render_template(
        "index.html",
        tools=ALL_TOOLS,
        package_manager=detect_package_manager() or "none",
        platform=sys.platform,
    )


@app.route("/api/scan")
def api_scan():
    """Equivalent to CLI 'list' / 'check'."""
    requested = request.args.get("tools", "")
    wanted = [t for t in requested.split(",") if t] or ALL_TOOLS

    result = detect_tools(wanted)
    for name, info in result.items():
        log_tool_check(name, info["status"])

    installed = sum(1 for i in result.values() if i["found"])
    return jsonify(
        {
            "tools": result,
            "summary": {
                "total": len(result),
                "installed": installed,
                "missing": len(result) - installed,
            },
        }
    )


@app.route("/api/suggest")
def api_suggest():
    """Suggested install command for a single tool."""
    tool = request.args.get("tool", "")
    return jsonify({"tool": tool, "command": suggest_install_command(tool)})


@app.route("/api/install", methods=["POST"])
def api_install():
    """Equivalent to CLI 'install [--dry-run]'."""
    body = request.get_json(force=True) or {}
    tools = body.get("tools", [])
    dry_run = bool(body.get("dry_run", True))

    results = {}
    for tool in tools:
        if dry_run:
            results[tool] = {
                "success": None,
                "output": suggest_install_command(tool),
            }
        else:
            success, output = install_tool(tool, assume_yes=True)
            log_installation(tool, "Success" if success else "Failed")
            results[tool] = {"success": success, "output": output}

    return jsonify({"results": results})


@app.route("/api/configure", methods=["POST"])
def api_configure():
    """Equivalent to CLI 'configure <tool> --path <path>'."""
    body = request.get_json(force=True) or {}
    tool = body.get("tool")
    path = body.get("path")

    if not tool or not path:
        return jsonify({"error": "tool and path are required"}), 400

    config = {"tool": tool, "path": path}
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)

    write_log(f"Configuration saved -> tool={tool}, path={path}")
    return jsonify({"saved": True, "config_file": CONFIG_FILE, "config": config})


@app.route("/api/configure")
def api_get_configure():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE) as f:
            return jsonify(json.load(f))
    return jsonify({})


@app.route("/api/report", methods=["POST"])
def api_generate_report():
    """Equivalent to CLI 'report'."""
    report_file = generate_report()
    log_report()

    with open(report_file, "r", encoding="utf-8") as f:
        content = f.read()

    return jsonify({"report_file": report_file, "content": content})


@app.route("/api/report/download")
def api_download_report():
    if os.path.exists(REPORT_FILE):
        return send_file(REPORT_FILE, as_attachment=True)
    return jsonify({"error": "No report generated yet"}), 404


@app.route("/api/logs")
def api_logs():
    n_lines = int(request.args.get("lines", 100))
    if not os.path.exists(LOG_FILE):
        return jsonify({"lines": []})

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    tail = [line.rstrip("\n") for line in lines[-n_lines:]]
    return jsonify({"lines": list(reversed(tail))})


@app.route("/api/logs/clear", methods=["POST"])
def api_logs_clear():
    open(LOG_FILE, "w").close()
    return jsonify({"cleared": True})


@app.route("/api/logs/download")
def api_logs_download():
    if os.path.exists(LOG_FILE):
        return send_file(LOG_FILE, as_attachment=True)
    return jsonify({"error": "No log file yet"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
