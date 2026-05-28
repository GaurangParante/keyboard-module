# Keyboard Module Practice

Small Python examples for practicing the [`keyboard`](https://pypi.org/project/keyboard/) module.

The scripts show how to:

- wait for a key press
- type text automatically
- press and release keys
- send keyboard shortcuts
- register abbreviations
- register hotkeys
- record and replay keystrokes

## Requirements

- Python 3.11 or newer
- Windows terminal or command prompt
- Project dependencies from `requirements.txt`

## Setup

Create and activate a virtual environment:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Run

Run the main practice script:

```powershell
python keyboard_modue.py
```

Or run the smaller working example:

```powershell
python working.py
```

## Notes

Keyboard automation sends real keystrokes to the active window. Before running the scripts, click into the app where you want the typing or shortcuts to happen.

Some systems may require running the terminal as administrator for global keyboard hooks and hotkeys to work correctly.
