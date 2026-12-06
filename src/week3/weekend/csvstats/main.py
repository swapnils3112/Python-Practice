import argparse
import csv
import json
from pathlib import Path

try:
    from .loader import load_csv
    from .stats import calculate_stats
except ImportError:
    # Allows debugging or running this file directly instead of using -m.
    from loader import load_csv
    from stats import calculate_stats


DEFAULT_CSV = (
    Path(__file__).resolve().parents[2] / "data" / "predictivemaintaince.csv"
)
DEFAULT_JSON = (
    Path(__file__).resolve().parents[2] / "data" / "results.json"
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Calculate CSV column statistics.")
    parser.add_argument(
        "csv_file",
        nargs="?",
        type=Path,
        default=DEFAULT_CSV,
        help="CSV file to analyze",
    )
    parser.add_argument(
        "json",
        type=Path,
        nargs="?",
        const=DEFAULT_JSON,
        default=DEFAULT_JSON,
        help="JSON output path (defaults to the project's results.json)",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()

    try:
        fieldnames, rows = load_csv(args.csv_file)
        results = calculate_stats(fieldnames, rows)

        if not results:
            print("No numeric columns found.")
            return

        for column, statistics in results.items():
            print(f"\n{column}:")
            for name, value in statistics.items():
                print(f"  {name}: {value}")

        if args.json:
            args.json.parent.mkdir(parents=True, exist_ok=True)
            with args.json.open("w", encoding="utf-8") as json_file:
                json.dump(results, json_file, indent=2)
            print(f"\nResults saved to {args.json}")

    except FileNotFoundError as error:
        print(f"Error: {error}")
    except csv.Error as error:
        print(f"Error: Invalid CSV - {error}")
    except ValueError as error:
        print(f"Error: {error}")
    except OSError as error:
        print(f"Error: Could not access file - {error}")


if __name__ == "__main__":
    main()
