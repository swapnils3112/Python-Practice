import csv
from pathlib import Path
from typing import Iterator


def load_csv(path: str | Path) -> tuple[list[str], list[dict[str, str | None]]]:
    """Load CSV field names and rows, raising clear errors for unusable files."""
    csv_path = Path(path)

    if not csv_path.exists():
        raise FileNotFoundError(f"File not found: {csv_path}")

    with csv_path.open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        if not reader.fieldnames:
            raise ValueError(f"CSV file is empty or has no header: {csv_path}")

        fieldnames = [name for name in reader.fieldnames if name]
        rows = list(reader)

    if not rows:
        raise ValueError(f"CSV file contains no data rows: {csv_path}")

    return fieldnames, rows
