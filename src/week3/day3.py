# Modules and Packages

# ☐ 3.1 Move parse_line() and safe_float() into logtools/parser.py, then import them in main.py.

from logtools import parser

print(f"value is  {parser.safe_float(2)}")
print(f"value is  {parser.safe_float("a")}")


# ☐ 3.2 Add if __name__ == "__main__": to parser.py with a quick self-test, and run it directly with uv run python -m logtools.parser.

# added the code in /logtools/parser.py

# ☐ 3.3 Add a third-party package with uv add rich, then print a coloured table of the log lines using rich. Check its docs at https://rich.readthedocs.io.

from logtools.console import my_console

#print("[blue underline]This print is from console")

my_console.print("[blue underline] Hello World !!!")

parser.parse_line()

# this fix is also added in /logtools/parser.py // set the parser.py