from typing import Iterable


def safe_number(value: object) -> float | None:
    if value is None:
        return None

    text = str(value).strip()
    if not text:
        return None

    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def calculate_stats(
    fieldnames: Iterable[str],
    rows: Iterable[dict[str, str | None]],
) -> dict[str, dict[str, float | int]]:
    """Detect numeric columns and calculate statistics for each one."""
    row_list = list(rows)
    results: dict[str, dict[str, float | int]] = {}

    for column in fieldnames:
        parsed_values: list[float] = []
        non_empty_count = 0

        for row in row_list:
            value = row.get(column)
            if value is not None and str(value).strip():
                non_empty_count += 1
                number = safe_number(value)
                if number is not None:
                    parsed_values.append(number)

        # A column is numeric when every non-empty value can be converted.
        if non_empty_count > 0 and len(parsed_values) == non_empty_count:
            results[column] = {
                "Count": len(parsed_values),
                "Min": min(parsed_values),
                "Max": max(parsed_values),
                "Mean": sum(parsed_values) / len(parsed_values),
                "Missing Values": len(row_list) - len(parsed_values),
            }

    return results
