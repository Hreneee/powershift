from datetime import date
from pathlib import Path

import requests
import yaml

ROOT = Path(__file__).resolve().parents[3]
ARCHIVES = ROOT / "data/raw/archives"


def load_config(filename):
    with open(ROOT / "config" / filename) as file:
        return yaml.safe_load(file)


def generate_months(start: date, end: date):
    current = start.replace(day=1) # Set the day of start date to the first day of the month

    while current <= end:
        yield current.strftime("%Y%m") # format current date into a string formatted as "YYYYMM"; yield is used to create a generator that produces a sequence of values over time, allowing the function to generate months one at a time without storing them all in memory at once.

        if current.month == 12:
            current = date(current.year + 1, 1, 1)
        else:
            current = date(current.year, current.month + 1, 1)


def download_archive(url: str, destination: Path):
    if destination.exists():
        print(f"Skipped: {destination.name}")
        return

    response = requests.get(url, timeout=90)
    response.raise_for_status()

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(response.content)

    print(f"Downloaded: {destination.name}")


def main():
    sources = load_config("sources.yaml")["sources"]
    experiment = load_config("experiment.yaml")["data"]

    start = date.fromisoformat(str(experiment["acquisition_start"]))
    end = date.fromisoformat(str(experiment["acquisition_end"]))

    if start > end:
        raise ValueError("Start date must precede end date.")

    for dataset, source in sources.items(): # dataset is the key, source is the value (dictionary) in the sources dictionary
        for month in generate_months(start, end):
            url = source["archive_url"].format(month=month)

            destination = (
                ARCHIVES / dataset / month[:4] / f"{month}.zip"
            )

            try:
                download_archive(url, destination)
            except requests.RequestException as error:
                print(f"Failed: {dataset}/{month}: {error}")


if __name__ == "__main__":
    main()