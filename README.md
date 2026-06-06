<div align="center">

# 🖥️ LLVM Obfuscator Studio

### Professional Desktop IDE for C/C++ Code Obfuscation

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![PyQt6](https://img.shields.io/badge/PyQt6-Desktop_GUI-41CD52?style=for-the-badge&logo=qt&logoColor=white)](https://pypi.org/project/PyQt6/)
[![LLVM](https://img.shields.io/badge/LLVM-15+-262D3A?style=for-the-badge&logo=llvm&logoColor=white)](https://llvm.org)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-0078D6?style=for-the-badge&logo=windows&logoColor=white)]()
[![NTRO](https://img.shields.io/badge/Built_for-NTRO-FF6B00?style=for-the-badge)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

<br/>

> **A full IDE-like desktop experience for LLVM-based C/C++ code obfuscation.**  
> Real-time console. Visual config panels. Multi-pass pipeline. All in a dark command-center UI.

<br/>

![App Screenshot](https://via.placeholder.com/1000x500/1e1e1e/4ec9b0?text=LLVM+Obfuscator+Studio+%7C+Professional+Edition)

</div>

---

## 📌 Table of Contents

- [✨ Features](#-features)
- [🔄 GUI vs CLI — What's Different](#-gui-vs-cli--whats-different)
- [🛠️ Tech Stack](#️-tech-stack)
- [🚀 Getting Started](#-getting-started)
- [🖼️ Interface Overview](#️-interface-overview)
- [⚙️ Obfuscation Settings](#️-obfuscation-settings)
- [📊 Output & Reports](#-output--reports)
- [📁 Project Structure](#-project-structure)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎨 **Dark IDE Interface** | VS Code-inspired professional dark theme built with PyQt6 |
| 📂 **Source File Explorer** | Project file panel with C/C++ file browser |
| 📝 **Integrated Code Editor** | Monospace editor with syntax placeholder & file loading |
| 🔒 **Visual Config Panels** | Checkboxes, spinboxes & dropdowns — no JSON editing needed |
| ⚡ **Threaded Pipeline** | Non-blocking `QThread` worker — UI stays responsive during obfuscation |
| 🖥️ **Real-time Console** | Color-coded timestamped build output (INFO / SUCCESS / WARNING / ERROR) |
| 📊 **Results Dashboard** | Post-obfuscation metrics dialog with full statistics |
| 💾 **Config Save/Load** | Export and import obfuscation settings as JSON |
| 🎯 **Multi-platform Build** | One-click compile for Windows or Linux targets |
| 📈 **Progress Indicator** | Indeterminate progress bar with status bar updates |

---

## 🔄 GUI vs CLI — What's Different

This is the **desktop companion** to the [`llvm-code-obfuscator`](https://github.com/mayurpatil10001/llvm-code-obfuscator) CLI tool. Same LLVM engine — completely different experience.

| | 🖥️ GUI (This Repo) | ⌨️ CLI Version |
|---|---|---|
| **Interface** | Full PyQt6 desktop IDE | Terminal / command-line |
| **Target User** | Security analysts, non-technical operators | Developers, DevOps, CI/CD pipelines |
| **Configuration** | Visual panels — checkboxes & spinboxes | JSON config file or CLI flags |
| **Output** | Color-coded real-time console | Terminal stdout logs |
| **Pipeline** | QThread worker with progress bar | Synchronous CLI execution |
| **Tech** | Python, PyQt6 | C++, CMake, LLVM passes |
| **Reports** | Built-in report viewer dialog | Auto-generated HTML/JSON files |
| **Best for** | Interactive sessions, demos, audits | Automation, scripting, batch processing |

---

## 🛠️ Tech Stack

<div align="center">

| Layer | Technology |
|---|---|
| **GUI Framework** | PyQt6 (Qt 6.x) |
| **Threading** | QThread, pyqtSignal / pyqtSlot |
| **Styling** | Qt StyleSheets (dark VS Code theme) |
| **Backend Engine** | LLVM 15+ / Clang |
| **Config Format** | JSON (save/load) |
| **Language** | Python 3.10+ |

</div>

---

## 🚀 Getting Started

### Prerequisites

```bash
Python 3.10+
LLVM 15+ (for actual obfuscation backend)
pip
```

### 1. Clone the Repository

```bash
git clone https://github.com/mayurpatil10001/llvm-obfuscator-gui.git
cd llvm-obfuscator-gui
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install PyQt6
```

### 3. Run the Application

```bash
python main.py
```

The desktop IDE launches immediately. No config needed to get started.

### Windows Convenience Scripts

```bash
start_mrfe.bat          # Starts full stack (API + GUI)
start_frontend.bat      # GUI only
```

---

## 🖼️ Interface Overview

The application is divided into three panels:

```
┌─────────────────────────────────────────────────────────────────┐
│  📂 File Menu │ 🔨 Build Menu │ 🛠️ Tools │ ❓ Help              │
├─────────────────────────────────────────────────────────────────┤
│  📂 Open │ 💾 Save │  ──  │ 🔒 Obfuscate │ ⚙️ Compile │ 📊 Report │
├──────────────┬──────────────────────────┬────────────────────────┤
│              │                          │                        │
│  PROJECT     │   SOURCE CODE EDITOR     │  OBFUSCATION SETTINGS  │
│  FILES       │                          │                        │
│              │   [ C/C++ source code ]  │  ▸ Control Flow        │
│  • main.cpp  │                          │    ☑ Flattening        │
│              │                          │    Iterations: [2]     │
│              ├──────────────────────────│                        │
│              │   BUILD OUTPUT / CONSOLE │  ▸ String Protection   │
│              │                          │    ☑ Encrypt Strings   │
│              │  [10:32:01] [INFO] Init  │    ☑ Key Rotation      │
│              │  [10:32:02] [SUCCESS] ✓  │                        │
│              │  [10:32:03] [INFO] Link  │  ▸ Code Insertion      │
│              │                          │    ☑ Bogus Code: 30%   │
│              │                          │                        │
│              │                          │  ▸ Advanced            │
│              │                          │    ☑ Anti-Debugging    │
│              │                          │    ☑ Rename Variables  │
└──────────────┴──────────────────────────┴────────────────────────┘
│ Ready                                          [████████░░] 80%  │
└─────────────────────────────────────────────────────────────────┘
```

---

## ⚙️ Obfuscation Settings

All settings are configurable via the right panel — no JSON editing required:

### Control Flow
| Setting | Description | Default |
|---|---|---|
| Enable Flattening | Transforms structured flow into switch-based dispatch | ✅ On |
| Iterations | Number of flattening passes | 2 |

### String Protection
| Setting | Description | Default |
|---|---|---|
| Encrypt Strings | AES-256 encryption of all string literals | ✅ On |
| Key Rotation | Rotate encryption keys between cycles | ✅ On |

### Code Insertion
| Setting | Description | Default |
|---|---|---|
| Insert Bogus Code | Add dead code and opaque predicates | ✅ On |
| Percentage | Volume of bogus code to insert | 30% |

### Advanced
| Setting | Description | Default |
|---|---|---|
| Anti-Debugging | Insert anti-debug checks | ✅ On |
| Rename Variables | Randomize all symbol names | ✅ On |
| Obfuscate Constants | Replace constants with expressions | ✅ On |
| Call Indirection | Indirect function calls via pointers | ✅ On |

### Build Options
| Setting | Description | Default |
|---|---|---|
| Max Cycles | Total obfuscation iterations | 3 |
| Target OS | Compile target platform | Auto |

---

## 📊 Output & Reports

After obfuscation completes, a **Results Dialog** appears with:

```
✓ Obfuscation Completed Successfully

Obfuscation Metrics:
  Strings Encrypted       →  15
  Functions Flattened     →  8
  Bogus Blocks Added      →  23
  Opaque Predicates Added →  12
  Variables Renamed       →  47
  Cycles Completed        →  3
  Original IR Size        →  1024 KB
  Obfuscated IR Size      →  2048 KB

Output Files:
  Binary  →  obfuscated_binary.exe
  Report  →  obfuscation_report.html
```

---

## 📁 Project Structure

```
llvm-obfuscator-gui/
│
├── main.py                  # Entry point — launches PyQt6 app
├── main_window.py           # EnhancedMainWindow class
├── obfuscation_worker.py    # QThread worker for pipeline
├── config/
│   └── default_config.json  # Default obfuscation settings
├── requirements.txt         # Python dependencies
└── README.md
```

---

## 🤝 Contributing

Contributions are welcome!

```bash
# Fork the repo, then:
git checkout -b feature/your-feature
git commit -m "feat: add your feature"
git push origin feature/your-feature
# Open a Pull Request
```

**Ideas for contributions:**
- QScintilla syntax highlighting in the editor
- LLVM IR diff viewer (before/after)
- Control flow graph visualizer
- Dark/light theme toggle
- Blockchain transaction viewer panel

---

## 🔗 Related

- **CLI Backend:** [`llvm-code-obfuscator`](https://github.com/mayurpatil10001/llvm-code-obfuscator) — command-line tool with blockchain audit trail
- **Docs:** `docs/architecture.md`, `docs/api_usage.md`, `docs/deployment.md`

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ for NTRO — National Technical Research Organisation**

Made by [Mayur Patil](https://github.com/mayurpatil10001)

⭐ Star this repo if it helped you!

</div>
