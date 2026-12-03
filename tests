from pathlib import Path
import pytest
from main import move_jpg_files


def test_moves_jpg_and_leaves_other_files(tmp_path: Path):
    source = tmp_path / "source"
    destination = tmp_path / "destination"
    source.mkdir()
    (source / "photo.jpg").write_text("image")
    (source / "notes.txt").write_text("text")

    moved, skipped = move_jpg_files(source, destination)

    assert (moved, skipped) == (1, 0)
    assert (destination / "photo.jpg").read_text() == "image"
    assert not (source / "photo.jpg").exists()
    assert (source / "notes.txt").exists()


def test_skips_existing_destination_file(tmp_path: Path):
    source = tmp_path / "source"
    destination = tmp_path / "destination"
    source.mkdir()
    destination.mkdir()
    (source / "same.jpg").write_text("source")
    (destination / "same.jpg").write_text("destination")

    moved, skipped = move_jpg_files(source, destination)

    assert (moved, skipped) == (0, 1)
    assert (destination / "same.jpg").read_text() == "destination"
    assert (source / "same.jpg").read_text() == "source"


def test_rejects_missing_source(tmp_path: Path):
    with pytest.raises(ValueError, match="Source folder"):
        move_jpg_files(tmp_path / "missing", tmp_path / "destination")


def test_rejects_destination_inside_source(tmp_path: Path):
    source = tmp_path / "source"
    source.mkdir()
    with pytest.raises(ValueError, match="inside the source"):
        move_jpg_files(source, source / "destination")
