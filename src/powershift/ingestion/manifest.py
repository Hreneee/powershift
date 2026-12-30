# Tracks downloaded files and their provenance: orginal URL, hash, and ingestion status. This allows us to avoid re-downloading or re-ingesting files that have not changed.

import csv
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[3]

EXTRACTED = ROOT / "data/raw/extracted"
MANIFEST = ROOT / "data/metadata/ingestion_manifest.csv"


def get_file_metadata(file_path, dataset):
    with open(file_path, encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file) # reads the CSV file one record at a time, returning each record as a list of strings

        next(reader, None)  # Skip header

        row_count = sum(1 for row in reader if row)

    return {
        "dataset": dataset,
        "file_name": file_path.name,
        "file_date": datetime.strptime(
            file_path.name[:8], "%Y%m%d"
        ).date().isoformat(),
        "file_path": str(file_path.relative_to(ROOT)),
        "file_size_bytes": file_path.stat().st_size, # get the size of the file in bytes using the stat() method of the Path object
        "row_count": row_count,
        "sha256": sha256(file_path.read_bytes()).hexdigest(),
        "manifest_created_at_utc": datetime.now(
            timezone.utc
        ).isoformat()
    }


def main():
    records = []

    for dataset_folder in EXTRACTED.iterdir():

        if not dataset_folder.is_dir():
            continue

        dataset = dataset_folder.name

        for file_path in sorted(dataset_folder.rglob("*.csv")):
            records.append(
                get_file_metadata(file_path, dataset)
            )

    if not records:
        print("No CSV files found.")
        return

    MANIFEST.parent.mkdir(parents=True, exist_ok=True)

    with open(MANIFEST, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )

        writer.writeheader()
        writer.writerows(records)

    print(f"Manifest created for {len(records)} files.")


if __name__ == "__main__":
    main()