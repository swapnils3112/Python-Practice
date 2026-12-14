
def create_log_file():
    readings = [
        ("2026-12-14", "10:00:00", "INFO", "Temperature=22.5"),
        ("2026-12-14", "10:01:00", "INFO", "Temperature=23.1"),
        ("2026-12-14", "10:02:00", "WARN", "Temperature=35.4"),
        ("2026-12-14", "10:03:00", "ERROR", "Sensor disconnected"),
    ]

    with open("sensor.log", "w", encoding="utf-8") as f:
        for date, time, level, message in readings:
            f.write(f"{date} {time} {level} {message}\n")