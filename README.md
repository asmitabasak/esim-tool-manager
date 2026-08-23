🚀 eSim Automated Tool Manager

A Python-based command-line application developed for the **eSim Semester Long Internship – Autumn 2026**.

The tool automates the detection, management, and verification of software dependencies required by the eSim Electronic Design Automation (EDA) ecosystem. It helps users quickly identify installed tools, detect missing dependencies, verify versions, and generate reports, reducing manual setup time and configuration errors.

---

# 📌 Problem Statement

eSim relies on several external software packages such as KiCad, Ngspice, Git, and Python. Manually installing, verifying, and configuring these tools can be difficult, especially for new users.

This project provides a lightweight **Automated Tool Manager** that simplifies this process through a single command-line interface.

---

# 🎯 Objectives

- Detect required software automatically.
- Verify installed versions.
- Identify missing dependencies.
- Recommend installation commands.
- Generate system reports.
- Maintain execution logs.
- Provide a simple and user-friendly CLI.

---

# ✨ Features

✔ Automatic Tool Detection

✔ Dependency Checker

✔ Version Checker

✔ Installation Suggestions

✔ Report Generation

✔ Logging System

✔ Cross-platform Support (Windows / Linux / macOS)

✔ Modular Python Architecture

---

# 🛠 Supported Tools

| Tool | Purpose |
|------|---------|
| Python | Runtime Environment |
| Git | Version Control |
| KiCad | PCB Design |
| Ngspice | Circuit Simulation |
| Gerbv | Gerber File Viewer |

---

# 📂 Project Structure

```
esim-tool-manager/
│
├── esim_tool_manager/
│   ├── __main__.py
│   ├── cli.py
│   ├── detector.py
│   ├── installers.py
│   ├── manager.py
│   ├── logger.py
│   ├── report_generator.py
│   └── version_checker.py
│
├── docs/
│   └── Design_Document.pdf
│
├── reports/
│
├── README.md
├── requirements.txt
└── LICENSE
```

---

# 🚀 Installation

```bash
git clone <repository-url>

cd esim-tool-manager

python -m esim_tool_manager
```

---

# 💻 Example Commands

Check all tools

```bash
python -m esim_tool_manager check
```

Check versions

```bash
python -m esim_tool_manager version
```

Generate report

```bash
python -m esim_tool_manager report
```

---

# 📄 Sample Output

```
=========================================
      eSim Automated Tool Manager
=========================================

Python     ✔ Installed
Git        ✔ Installed
KiCad      ✘ Not Installed
Ngspice    ✔ Installed

Report Generated Successfully.
```

---

# 🔮 Future Scope

- Automatic tool installation
- Automatic update checker
- GUI version using Tkinter/PyQt
- Environment configuration
- Plugin management

---

# 👩‍💻 Developed By

**Asmita Basak**

B.Tech Electronics & Communication Engineering

Project developed as part of the **eSim Semester Long Internship Screening Task – Autumn 2026**.
  ## 📹 Video Demonstration
Check out a short video demonstration of the eSim Tool Manager CLI in action:
* 🎬 [Watch Demo Video on Google Drive](https://drive.google.com/file/d/1lRI-miJ9tii3SxfA7pIORBq546nAU_VF/view?usp=drivesdk)
## 📄 Design Document & Demonstration
* 📄 **Design Document:** [View eSim Tool Manager Design Document](https://ap.wps.com/cms/docs/d/cbCaek3k543ncLL0?sa=601.1074)
* 📹 **Video Demonstration:** [Watch Video Demo on Google Drive](https://drive.google.com/file/d/1lRI-miJ9tii3SxfA7pIORBq546nAU_VF/view?usp=drivesdk)

