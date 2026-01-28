# Name-Driven PDF Splitter

This tool splits a single PDF document into multiple individual PDF files, naming each one based on a list of names provided in an Excel file.

## Features
- **Auto-detection**: Automatically finds any Excel (`.xlsx`) and PDF (`.pdf`) files in the folder.
- **Easy Names**: Automatically names output files based on the "Name" column in your Excel.
- **Smart Formatting**: Cleans filenames to ensure they are valid and safe.
- **Automatic Setup**: Automatically creates the `Split/` folder if it's missing.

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
1. **Prepare your input files**:
   - Place one Excel file (`.xlsx`) containing a **Name** column.
   - Place one PDF file (`.pdf`) you want to split.
   - *(Note: The script automatically detects these files, so you don't need exact names like `name_list.xlsx` or `document.pdf` anymore!)*
2. **Run the script**:
   ```bash
   python main.py
   ```
3. **Check the results**:
   - The individual PDF files will be saved in the `Split/` directory.

## File Structure
- `main.py`: The main execution script.
- `requirements.txt`: List of Python dependencies (uses `pypdf`).
- `staff_ids.xlsx`: (Input) List of names.
- `document.pdf`: (Input) PDF file to split.
- `Split/`: (Output) Directory for splitted PDF files.
- `.gitignore`: Specifies files for Git to ignore.
