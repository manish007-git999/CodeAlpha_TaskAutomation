"""Safely move .jpg files from one folder to another."""
import argparse
import shutil
from pathlib import Path


def move_jpg_files(source_dir: Path, destination_dir: Path) -> tuple[int, int]:
    """
    Move JPG files directly inside source_dir to destination_dir.

    Files with an existing destination name are skipped to prevent overwriting.
    Returns (moved_count, skipped_count).
    """
    source = source_dir.expanduser().resolve()
    destination = destination_dir.expanduser().resolve()

    if not source.exists() or not source.is_dir():
        raise ValueError(f"Source folder does not exist or is not a directory: {source}")
    if source == destination:
        raise ValueError("Source and destination folders must be different.")

    destination.mkdir(parents=True, exist_ok=True)
    if destination.is_relative_to(source):
        raise ValueError("Destination cannot be inside the source folder.")

    moved = 0
    skipped = 0
    for item in source.iterdir():
        if not item.is_file() or item.suffix.lower() != ".jpg":
            continue
        target = destination / item.name
        if target.exists():
            print(f"Skipped (destination already exists): {item.name}")
            skipped += 1
            continue
        shutil.move(str(item), str(target))
        print(f"Moved: {item.name}")
        moved += 1

    return moved, skipped


def main() -> None:
    """Parse folder arguments and run the file automation."""
    parser = argparse.ArgumentParser(
        description="Move .jpg files from a source folder into a destination folder."
    )
    parser.add_argument("source", type=Path, help="Folder containing JPG files")
    parser.add_argument("destination", type=Path, help="Folder to receive JPG files")
    args = parser.parse_args()

    try:
        moved, skipped = move_jpg_files(args.source, args.destination)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"\nFinished. Moved: {moved}; skipped: {skipped}.")


if __name__ == "__main__":
    main()
