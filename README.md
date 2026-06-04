# stack-sleuth

> A CLI tool that wraps your commands, catches errors, and automatically fetches the top StackOverflow solution right in your terminal.

![Python](https://img.shields.io/badge/python-3.11-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Status](https://img.shields.io/badge/status-active-brightgreen)

## Features
- Wraps any standard CLI command seamlessly
- Automatically catches and parses stderr if a command crashes
- Queries the public StackExchange API for the most relevant solution
- Formats and displays the top accepted answer using beautiful Markdown syntax
- No API keys or accounts required for standard usage

## Demo
```text
$ sleuth python crash.py
🕵️  Sleuth is watching: python crash.py

Command failed with exit code 1
Traceback (most recent call last):
  File "crash.py", line 1, in <module>
    print(1 / 0)
ZeroDivisionError: division by zero

╭──────────────────────── Top StackOverflow Solution ─────────────────────────╮
│ **Solution Found:** Python - ZeroDivisionError: division by zero          │
│ **Link:** https://stackoverflow.com/questions/xxxxxx                      │
│                                                                             │
│ You are attempting to divide a number by zero, which is mathematically      │
│ undefined. Make sure your denominator is not zero before dividing.          │
╰─────────────────────────────────────────────────────────────────────────────╯
```

## Getting Started

### Prerequisites
- Python 3.11 or higher
- pip

### Installation
1. Clone the repository
```bash
git clone https://github.com/yourusername/stack-sleuth.git
```
2. Navigate into the directory
```bash
cd stack-sleuth
```
3. Install the application locally
```bash
pip install -e .
```

### Configuration
By default, the StackExchange API provides 300 free requests per day without a key. 
If you need higher limits, you can register a free app on StackExchange and add the key to a `.env` file based on `.env.example`.

## Usage
1. Wrap a python script:
```bash
sleuth python script.py
```
2. Wrap a Node script:
```bash
sleuth node app.js
```
3. Wrap arbitrary commands:
```bash
sleuth git checkout non_existent_branch
```

## Project Structure
```text
stack-sleuth/
├── stack_sleuth/
│   ├── __init__.py        # Package exports
│   ├── cli.py             # CLI argument parsing and rich UI
│   ├── runner.py          # Command execution and stderr extraction
│   └── stackoverflow.py   # StackExchange API client
├── tests/
│   ├── __init__.py
│   ├── test_runner.py     # Unit tests for the runner
│   └── test_stackoverflow.py # Unit tests for API client
├── requirements.txt       # Dependencies
├── setup.py               # Package build script
├── README.md              # Project documentation
├── .gitignore             # Ignored files
└── .env.example           # Environment configuration template
```

## Running Tests
```bash
python -m unittest discover tests
```

## Contributing
Pull requests are welcome! If you're adding a major feature, please open an issue first to discuss the proposed change.

## License
MIT License
