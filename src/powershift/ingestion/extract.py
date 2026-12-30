"""Extract CSV files from a ZIP archive and save them to disk."""
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[3]

ARCHIVES = ROOT / "data/raw/archives"
EXTRACTED = ROOT / "data/raw/extracted"


def extract_archive(archive_path, dataset):
    with ZipFile(archive_path, "r") as archive:

        for member in archive.namelist():
            filename = Path(member).name

            if not filename.lower().endswith(".csv"): # if the filename does not end with ".csv" (case-insensitive), skip this file and continue to the next member in the archive
                continue

            year = filename[:4]
            month = filename[4:6]

            destination = (
                EXTRACTED / dataset / year / month / filename
            )

            if destination.exists():
                print(f"Skipped: {filename}")
                continue

            destination.parent.mkdir(
                parents=True, exist_ok=True
            )

            destination.write_bytes(archive.read(member)) # save the contents of the member file from the archive to the destination path on disk

            print(f"Extracted: {filename}")


def main():
    for dataset_folder in ARCHIVES.iterdir():

        if not dataset_folder.is_dir():
            continue

        dataset = dataset_folder.name

        for archive_path in dataset_folder.rglob("*.zip"): # recursively search for all ZIP files in the dataset folder and its subdirectories
            extract_archive(archive_path, dataset)


if __name__ == "__main__":
    main()