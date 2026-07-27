# SEOS Shell Factory Plugin

A SEOS plugin that acts as your automated DevOps assistant. It generates robust Bash scripts, saves them directly to your disk, and automatically grants execution permissions (`chmod +x`).

---

## Features

- **Autonomous Generation**  
  Generates complete Bash scripts based on your description.

- **Direct to Disk**  
  Writes the generated script directly into the `scripts/` folder of your active project.

- **Auto-Executable**  
  Automatically applies execution permissions (`chmod +x` / `0o755`) so the script is ready to run immediately.

- **Robust Scripting**  
  Instructs the LLM to generate scripts following best practices, including:
  - `#!/bin/bash`
  - `set -e` for error handling
  - Inline comments
  - Readable and maintainable code

---

## Installation

From the SEOS console, run:

```bash
/install https://github.com/martinmoya/seos-shell-factory.git
```

---

## Usage

Use the `/shell` command followed by a description of the script you want to generate.

### Syntax

```text
/shell <description>
```

### Examples

```text
/shell A script that backs up the /var/log directory to a tar.gz file with today's date

/shell A script to monitor CPU usage and send an alert if it exceeds 90%

/shell A script to clean up Docker dangling images
```

SEOS will:

1. Generate the requested Bash script.
2. Save it in the `scripts/` directory.
3. Automatically make it executable.

You can then execute it directly:

```bash
./scripts/backup_logs.sh
```

---

## Requirements

- **SEOS** v3.0.0 or later.
- **Linux** or **macOS** for automatic execution permission support (`chmod +x`).

> **Note:** On Windows, the script will be generated and saved correctly, but executable permissions depend on the underlying filesystem and environment.

---
