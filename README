# CodeAlpha Task Automation: JPG File Organizer

A command-line Python script that moves `.jpg` files from one folder into another.

## Features
- Takes source and destination folders as command-line arguments.
- Moves `.jpg` files in the source folder (not subfolders).
- Creates the destination folder when it does not exist.
- Skips files when a file with the same name already exists at the destination.
- Leaves non-JPG files untouched.
- Reports moved and skipped counts.

## Safety behaviour
This script moves files, so the originals leave the source folder after a successful move. Test first with sample files or a backup. It does not overwrite an existing destination file. It processes only files directly inside the source folder, not nested folders.

## Technologies
- Python 3.10+
- `argparse`, `pathlib`, and `shutil` (standard library)
- pytest

## Installation
```bash
python -m venv .venv
```
Activate:
- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- Windows CMD: `.venv\Scripts\activate.bat`
- macOS/Linux: `source .venv/bin/activate`

Install test dependency:
```bash
python -m pip install -r requirements.txt
```

## Usage
```bash
python main.py "C:\Users\YourName\Pictures\Source" "C:\Users\YourName\Pictures\JPG"
```
Replace the example paths with folders on your computer. On macOS/Linux, use paths such as:
```bash
python main.py "/home/yourname/Pictures/Source" "/home/yourname/Pictures/JPG"
```

## Test
```bash
python -m pytest -v
```

## Project structure
```text
CodeAlpha_TaskAutomation/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_main.py
```

## Future improvements
- Add a dry-run option.
- Support additional image extensions.
- Add recursive folder processing with explicit user confirmation.
