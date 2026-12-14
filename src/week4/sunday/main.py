from createlog import create_log_file
from LogEntry import LogEntry

entries = []

with open("sensor.log", encoding="utf-8") as f:
    for line in f:
        entry = LogEntry.from_line(line)
        entries.append(entry)


counts = {"INFO": 0, "WARN": 0, "ERROR": 0}

for entry in entries:
    counts[entry.level] += 1

print("=== Health Report ===")
for level, count in counts.items():
    print(f"{level}: {count}")     

if counts["ERROR"] >= 1:
    print("Status: UNHEALTHY")
else:
    print("Status: HEALTHY")


# OR

# info_count = 0
# warn_count = 0
# error_count = 0

# for entry in entries:
#     if entry.level == "INFO":
#         info_count += 1
#     elif entry.level == "WARN":
#         warn_count += 1
#     elif entry.level == "ERROR":
#         error_count += 1

# print("=== Health Report ===")
# print(f"INFO  : {info_count}")
# print(f"WARN  : {warn_count}")
# print(f"ERROR : {error_count}")

# if error_count > 0:
#     print("Status: UNHEALTHY")
# elif warn_count > 0:
#     print("Status: WARNING")
# else:
#     print("Status: HEALTHY")