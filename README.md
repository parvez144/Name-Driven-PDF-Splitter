# Name-Driven PDF Splitter

This tool splits a single PDF document into multiple individual PDF files, naming each one based on a list of names provided in an Excel file.

## Features
- splits a PDF file page by page.
- Automatically names output files using an Excel list.
- Sanitizes filenames to prevent errors.
- Robust error handling and directory management.

## Prerequisites
- Python 3.6+
- Required libraries (see `requirements.txt`)

## Installation
1. Clone the repository or download the source code.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Prepare your input files:
   - `staff_ids.xlsx`: An Excel file with a column named **Name**.
   - `document.pdf`: The PDF file you want to split.
2. Run the script:
   ```bash
   python main.py
   ```
3. The splitted PDF files will be saved in the `Split/` directory.

## File Structure
- `main.py`: The main execution script.
- `requirements.txt`: List of Python dependencies (uses `pypdf`).
- `staff_ids.xlsx`: (Input) List of names.
- `document.pdf`: (Input) PDF file to split.
- `Split/`: (Output) Directory for splitted PDF files.
- `.gitignore`: Specifies files for Git to ignore.
