# File Backup Automation Tool

## Overview

This project is a Python automation script that creates timestamped ZIP backups of folders.

The program prompts the user to enter the name of a folder, verifies that the folder exists, creates a backup in ZIP format, and stores the archive inside a `backups` directory.

The goal of this project was to practice Python automation, file management, and working with the Python standard library while building a practical tool that resembles real-world automation tasks.

---

## Features

- Prompts the user for a folder to back up
- Verifies that the folder exists before continuing
- Automatically creates a `backups` folder if one does not already exist
- Generates a unique timestamp for every backup
- Compresses the selected folder into a ZIP archive
- Displays a confirmation message when the backup is complete

---

## Technologies Used

- Python 3
- pathlib
- datetime
- shutil
- Git
- GitHub

---

## Project Structure

```
file-backup-tool/
│
├── backup.py
├── README.md
├── backups/
└── test-folder/
```

---

## How to Run

1. Open a terminal inside the `file-backup-tool` directory.
2. Run the program:

```bash
python3 backup.py
```

3. Enter the name or path of the folder you want to back up.
4. The program will create a timestamped ZIP file inside the `backups` folder.

---

## Example Output

```
Enter the folder you want to back up:
test-folder

Folder found! Preparing backup...

Backup completed successfully!
Source folder: test-folder
Backup location: backups/test-folder_2026-07-26_07-57-09.zip
```

---

## Skills Demonstrated

- Python scripting
- File and directory management
- Object-oriented programming with `pathlib`
- Working with Python modules
- Input validation
- Creating ZIP archives
- Automation scripting
- Git and GitHub version control

---

## Future Improvements

- Continue prompting until the user enters a valid folder
- Add exception handling with `try` / `except`
- Allow users to choose the backup destination
- Automatically remove old backups
- Record backup history in a log file
- Add unit tests