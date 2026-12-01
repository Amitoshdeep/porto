# Porto

**Take control of your ports.**

![Status](https://img.shields.io/badge/status-alpha-orange)
![Python](https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white)
[![Release](https://img.shields.io/github/v/release/Amitoshdeep/porto?include_prereleases&color=orange&logo=github)](https://github.com/Amitoshdeep/porto/releases)

A lightweight command-line utility to discover, inspect, and free local TCP ports.

```bash
porto list
porto inspect 3000
porto free 3000
```

> **Alpha software:** Porto is experimental. Use the `free` command only on disposable development processes, never on production systems or important services.

## Why Porto?

Starting a development server only to discover that its port is already occupied is frustrating. Porto brings port discovery, process identification, and interactive termination into one readable CLI, without requiring you to memorize system-specific commands.

## Features

- Discover listening TCP ports and their associated process IDs.
- Inspect a specific port and identify its owning processes.
- Terminate recognized Python and Node.js processes with confirmation.
- Validate port numbers between 1 and 65535.
- Display results in readable, color-coded terminal tables.

## Installation

### Prerequisites

- Python 3.10 or newer (declared minimum; tested on Windows with Python 3.13).
- [pipx](https://pipx.pypa.io/) for isolated CLI installation.

Install pipx if necessary:

```bash
python -m pip install --user pipx
python -m pipx ensurepath
```

Restart your terminal. Download `porto-0.1.0a1-py3-none-any.whl` from [GitHub Releases](https://github.com/Amitoshdeep/porto/releases), then run the following command from the download directory:

```bash
pipx install ./porto-0.1.0a1-py3-none-any.whl
```

Verify the installation:

```bash
porto --help
```

Porto is now available from any directory in your terminal, provided the pipx executable directory is on your PATH.

### Troubleshooting installation

If pipx fails while creating a virtual environment using its `uv` backend, try the standard pip backend instead (on pipx versions that support backend selection):

```bash
pipx install ./porto-0.1.0a1-py3-none-any.whl --backend pip
```

If `porto` is not recognized, run `python -m pipx ensurepath` and restart your terminal.

## Usage

### List listening ports

```bash
porto list
```

Displays listening TCP ports, process IDs and process names when available.

Example output (illustrative):

```text
        Listening TCP Ports
┏━━━━━━┳━━━━━━┳━━━━━━━━━━━━┓
┃ PORT ┃ PID  ┃ Process    ┃
┡━━━━━━╇━━━━━━╇━━━━━━━━━━━━┩
│ 3000 │ 4820 │ node.exe   │
│ 8765 │ 6201 │ python.exe │
└──────┴──────┴────────────┘
```

### Inspect a port

```bash
porto inspect 3000
```

Shows listening processes associated with the specified TCP port.

### Free a port (experimental)

```bash
porto free 3000
```

Porto displays matching processes, checks whether their names are allowed, asks for confirmation, and rechecks port ownership before attempting termination.

**Warning:** This terminates a process, not just a socket. Other services or ports owned by that process may also be affected.

### Command reference

| Command | Description |
| --- | --- |
| `porto list` | List listening TCP ports |
| `porto inspect <port>` | Inspect a specific listening port |
| `porto free <port>` | Attempt to terminate a supported process occupying a port |
| `porto --help` | Display available commands |
| `porto free --help` | Display help for the free command |

## Safety and limitations

Porto rejects missing or low PIDs (4 and below), restricts termination to recognized Python and Node.js process names, requires confirmation, and rechecks listening socket ownership before termination. These checks reduce risk but do not guarantee safety. A process name alone does not establish that a process is disposable.

- PID reuse protection is incomplete.
- Process exit does not guarantee that the port has been released; post-termination verification is pending.
- Permissions and operating-system behavior may limit process discovery or termination.
- Only listening TCP sockets are supported; UDP is outside the current scope.
- Linux, macOS and Python 3.10 compatibility have not been verified.
- Automated tests are pending.

## Development

Clone the repository:

```bash
git clone https://github.com/Amitoshdeep/porto.git
cd porto
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows using Git Bash:

```bash
source .venv/Scripts/activate
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install Porto in editable mode:

```bash
python -m pip install -e .
porto --help
```

### Project structure

```text
porto/
├── src/
│   └── porto/
│       ├── __init__.py
│       └── cli.py
├── .gitignore
├── pyproject.toml
└── README.md
```

### Build from source

```bash
python -m pip install build
python -m build
```

The wheel and source distribution are generated in `dist/`.

### Manual testing

In a separate terminal, start a disposable Python HTTP server:

```bash
python -m http.server 8765 --bind 127.0.0.1
```

In another terminal:

```bash
porto inspect 8765
porto free 8765
porto inspect 8765
```

Confirm termination only after checking that the displayed PID belongs to the disposable server you started. Check the final inspection to verify whether the port is no longer listening.

## Built with

| Technology | Purpose |
| --- | --- |
| [Python](https://www.python.org/) | Core application |
| [Typer](https://typer.tiangolo.com/) | Command-line interface |
| [psutil](https://psutil.readthedocs.io/) | Process and network inspection |
| [Rich](https://rich.readthedocs.io/) | Terminal formatting |
| [Setuptools](https://setuptools.pypa.io/) | Python packaging |

## Roadmap

- [x] TCP port discovery and inspection
- [x] Interactive process termination
- [x] Port number validation
- [x] Python packaging and isolated CLI installation
- [ ] Enhanced process identity verification
- [ ] Post-termination port verification
- [ ] Improved permission error handling
- [ ] Automated tests
- [ ] Linux and macOS testing
- [ ] PyPI distribution

## Contributing

Bug reports, suggestions and pull requests are welcome. [Open an issue](https://github.com/Amitoshdeep/porto/issues). When reporting a bug, include your operating system, Python version, Porto version, the command you ran and the relevant error output. Remove any sensitive information before sharing logs.

## Uninstall

```bash
pipx uninstall porto
```

---

**Porto** — Built for developers who just want their ports back.
