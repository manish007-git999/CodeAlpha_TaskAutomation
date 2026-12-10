import os
import shutil
import hashlib
import logging
from pathlib import Path
from datetime import datetime

# Project directories
BASE_DIR = Path(__file__).resolve().parent
BACKUP_DIR = BASE_DIR / "backup"
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "logs"

for folder in [BACKUP_DIR, REPORT_DIR, LOG_DIR]:
    folder.mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=LOG_DIR / "automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def get_folder():
    """Get and validate a folder path from the user."""
    folder = Path(input("Enter folder path: ").strip().strip('"'))

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path!")
        return None

    return folder.resolve()


def unique_path(destination):
    """Prevent overwriting files with the same name."""
    if not destination.exists():
        return destination

    counter = 1
    while True:
        new_path = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        if not new_path.exists():
            return new_path
        counter += 1


def organize_files():
    """Organize files into folders based on extensions."""
    folder = get_folder()
    if not folder:
        return

    count = 0

    for file in folder.iterdir():
        if file.is_file():
            extension = file.suffix.lower().lstrip(".")
            category = extension if extension else "No Extension"

            target_folder = folder / category
            target_folder.mkdir(exist_ok=True)

            destination = unique_path(target_folder / file.name)

            try:
                shutil.move(str(file), str(destination))
                count += 1
            except OSError as error:
                print(f"Could not move {file.name}: {error}")

    logging.info("Organized %s files in %s", count, folder)
    print(f"Successfully organized {count} files.")


def calculate_hash(file_path):
    """Calculate SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def find_duplicates():
    """Find duplicate files using SHA-256 hashes."""
    folder = get_folder()
    if not folder:
        return

    hashes = {}
    duplicates = []

    for file in folder.rglob("*"):
        if file.is_file():
            try:
                file_hash = calculate_hash(file)

                if file_hash in hashes:
                    duplicates.append((file, hashes[file_hash]))
                else:
                    hashes[file_hash] = file

            except OSError as error:
                print(f"Could not read {file}: {error}")

    print("\nDUPLICATE FILES")
    print("-" * 40)

    if not duplicates:
        print("No duplicate files found.")
    else:
        for duplicate, original in duplicates:
            print(f"Duplicate: {duplicate}")
            print(f"Original : {original}\n")

    logging.info("Duplicate scan completed: %s duplicates", len(duplicates))


def create_backup():
    """Copy a folder into the project's backup directory."""
    folder = get_folder()
    if not folder:
        return

    destination = unique_path(
        BACKUP_DIR / f"{folder.name}_{datetime.now():%Y%m%d_%H%M%S}"
    )

    try:
        shutil.copytree(folder, destination)
        logging.info("Backup created: %s", destination)
        print(f"Backup created successfully: {destination}")
    except OSError as error:
        print(f"Backup failed: {error}")


def clean_empty_folders():
    """Find empty folders and remove them after confirmation."""
    folder = get_folder()
    if not folder:
        return

    empty_folders = []

    # Deepest folders are checked first.
    for current, directories, files in os.walk(folder, topdown=False):
        current_path = Path(current)

        if current_path == folder:
            continue

        try:
            if not any(current_path.iterdir()):
                empty_folders.append(current_path)
        except OSError:
            continue

    if not empty_folders:
        print("No empty folders found.")
        return

    print("\nEmpty folders:")
    for item in empty_folders:
        print(item)

    confirm = input("\nDelete these folders? (yes/no): ").lower()

    if confirm == "yes":
        deleted = 0
        for item in empty_folders:
            try:
                item.rmdir()
                deleted += 1
            except OSError:
                pass

        logging.info("Removed %s empty folders", deleted)
        print(f"Removed {deleted} empty folders.")
    else:
        print("Cleanup cancelled.")


def find_large_files():
    """Find files larger than a user-defined size in MB."""
    folder = get_folder()
    if not folder:
        return

    try:
        minimum_size = float(input("Minimum file size (MB): "))
        if minimum_size < 0:
            raise ValueError
    except ValueError:
        print("Enter a valid non-negative number.")
        return

    print("\nLARGE FILES")
    print("-" * 40)

    count = 0

    for file in folder.rglob("*"):
        if file.is_file():
            try:
                size_mb = file.stat().st_size / (1024 * 1024)

                if size_mb >= minimum_size:
                    print(f"{file} - {size_mb:.2f} MB")
                    count += 1
            except OSError:
                continue

    print(f"\nTotal large files: {count}")


def search_files():
    """Search files by name."""
    folder = get_folder()
    if not folder:
        return

    keyword = input("Enter file name or keyword: ").strip().lower()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    results = [
        file for file in folder.rglob("*")
        if file.is_file() and keyword in file.name.lower()
    ]

    print("\nSEARCH RESULTS")
    print("-" * 40)

    if results:
        for result in results:
            print(result)
    else:
        print("No matching files found.")

    logging.info("File search completed: %s results", len(results))


def generate_report():
    """Generate a text report about a selected folder."""
    folder = get_folder()
    if not folder:
        return

    file_count = 0
    folder_count = 0
    total_size = 0

    for item in folder.rglob("*"):
        try:
            if item.is_file():
                file_count += 1
                total_size += item.stat().st_size
            elif item.is_dir():
                folder_count += 1
        except OSError:
            continue

    report = (
        "PYTHON TASK AUTOMATION REPORT\n"
        + "=" * 40 + "\n"
        + f"Date: {datetime.now()}\n"
        + f"Scanned folder: {folder}\n"
        + f"Total files: {file_count}\n"
        + f"Total folders: {folder_count}\n"
        + f"Total size: {total_size / (1024 * 1024):.2f} MB\n"
    )

    report_file = REPORT_DIR / (
        f"report_{datetime.now():%Y%m%d_%H%M%S}.txt"
    )

    report_file.write_text(report, encoding="utf-8")

    logging.info("Report generated: %s", report_file)
    print("\n" + report)
    print(f"Report saved at: {report_file}")


def main():
    """Display the main automation menu."""
    while True:
        print("\n" + "=" * 45)
        print("       PYTHON TASK AUTOMATION SYSTEM")
        print("=" * 45)
        print("1. Organize Files")
        print("2. Find Duplicate Files")
        print("3. Create Folder Backup")
        print("4. Clean Empty Folders")
        print("5. Find Large Files")
        print("6. Search Files")
        print("7. Generate Folder Report")
        print("8. View Automation Log")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ").strip()

        actions = {
            "1": organize_files,
            "2": find_duplicates,
            "3": create_backup,
            "4": clean_empty_folders,
            "5": find_large_files,
            "6": search_files,
            "7": generate_report,
        }

        if choice in actions:
            try:
                actions[choice]()
            except (OSError, PermissionError) as error:
                print(f"Operation failed: {error}")

        elif choice == "8":
            log_file = LOG_DIR / "automation.log"
            if log_file.exists():
                print(log_file.read_text(encoding="utf-8"))
            else:
                print("No logs available.")

        elif choice == "9":
            print("Thank you for using Python Task Automation!")
            break

        else:
            print("Invalid choice! Select from 1 to 9.")


if __name__ == "__main__":
    main()
