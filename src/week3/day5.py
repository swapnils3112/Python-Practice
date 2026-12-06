# 5.1 Create data/pressure.csv with the columns
# timestamp,sensor,value_bar
# and about 15 rows for 3 sensors. Include one row with a bad value such as n/a.

import csv

rows = [
    ["2026-12-02 08:00:00", "sensor_1", 12.5],
    ["2026-12-02 08:00:00", "sensor_2", 15.2],
    ["2026-12-02 08:00:00", "sensor_3", 11.8],
    ["2026-12-02 09:00:00", "sensor_1", 12.7],
    ["2026-12-02 09:00:00", "sensor_2", 15.4],
    ["2026-12-02 09:00:00", "sensor_3", 12.0],
    ["2026-12-02 10:00:00", "sensor_1", 12.6],
    ["2026-12-02 10:00:00", "sensor_2", "n/a"],  # bad value
    ["2026-12-02 10:00:00", "sensor_3", 15.5],
    ["2026-12-02 11:00:00", "sensor_1", 12.8],
    ["2026-12-02 11:00:00", "sensor_2", 15.6],
    ["2026-12-02 11:00:00", "sensor_3", 12.1],
    ["2026-12-02 12:00:00", "sensor_1", 13.0],
    ["2026-12-02 12:00:00", "sensor_2", 15.8],
    ["2026-12-02 12:00:00", "sensor_3", 12.3],
]

with open("data/pressure.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "sensor", "value_bar"])
    writer.writerows(rows)

# 5.2 Read it with csv.DictReader and skip the bad rows using safe_float.
# Print how many rows were skipped.

from logtools.parser import safe_float

readings_by_sensor = {}
skipped_rows = 0

with open("data/pressure.csv", newline="") as read_file:
    reader = csv.DictReader(read_file)
    for read in reader:
        value = safe_float(read["value_bar"])
        if value is None:
            skipped_rows += 1
            continue
        readings_by_sensor.setdefault(read["sensor"], []).append(value)

print(f"Skipped {skipped_rows} bad row(s).")
print(readings_by_sensor)


# 5.3 Write a summary CSV with the columns
# sensor,min,max,avg
# using csv.DictWriter.
with open("data/pressure_summary.csv", "w", newline="") as summary_file:
    fieldnames = ["sensor", "min", "max", "avg"]
    writer = csv.DictWriter(summary_file, fieldnames=fieldnames)
    writer.writeheader()
    for sensor, readings in readings_by_sensor.items():
        writer.writerow({
            "sensor": sensor,
            "min": min(readings),
            "max": max(readings),
            "avg": sum(readings) / len(readings),
        })