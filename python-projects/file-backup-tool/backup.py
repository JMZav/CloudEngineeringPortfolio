# ==============================
# File Backup Automation Tool
# ==============================
#
# This program asks the user for a folder,
# checks that it exists, creates a timestamp,
# compresses the folder into a ZIP archive,
# and stores the backup inside a backup folder.
#

from pathlib import Path
# Import the Path class so we can work with files and folders as objects.

from datetime import datetime
# Import the datetime class so we can generate a timestamp.

import shutil
# Import shutil, which provides high-level file operations such as creating ZIP archives.


# Ask the user which folder they would like to back up.
backup_folder = input("Enter the folder you want to back up: ")

# Convert the user's input (a string) into a Path object.
# Path objects have methods we can use
folder_path = Path(backup_folder)

# Check whether the folder entered by the user actually exists.
if folder_path.exists():

    print("Folder found! Preparing backup...")

    # Create a Path object representing the backups directory.
    backups_folder = Path("backups")

    # Check whether the backups folder already exists.
    # If it doesn't, create it.
    if not backups_folder.exists():
        backups_folder.mkdir()

    # Generate the current date and time.
    # strftime() formats it into a filename-friendly string.
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Create a unique backup filename using the folder name and timestamp.
    # folder_path.name returns only the folder's name, not the entire path.
    backup_name = f"{folder_path.name}_{timestamp}"

    # Combine the backups folder and backup name into a single path.
    # The "/" operator joins paths together when using Path objects.
    backup_path = backups_folder / backup_name

    # Create the ZIP archive.
    #
    # Argument 1: Where to save the archive and its base name.
    # Argument 2: Archive format ("zip").
    # Argument 3: The folder that should be compressed.
    shutil.make_archive(backup_path, "zip", folder_path)

    # Inform the user that the backup was created successfully.
    print("\nBackup completed successfully!")
    print(f"Source folder: {folder_path}")
    print(f"Backup location: {backup_path}.zip")

else:
    # If the folder does not exist, notify the user.
    print("Sorry, folder not found.")
