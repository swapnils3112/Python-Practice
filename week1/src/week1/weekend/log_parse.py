#  parse_log_line("2026-11-12 10:32:01 ERROR Valve 3 stuck"),which returns (date, time, level, message)
# Uses split(maxsplit=3)

def parse_log_line(my_str: str):
    my_list = my_str.split(sep=" ",maxsplit=3)
    return my_list

lst = parse_log_line("2026-11-12 10:32:01 ERROR Valve 3 stuck")
print(f"date = {lst[0]}  time = {lst[1]} level = {lst[2]} message = {lst[3]}")