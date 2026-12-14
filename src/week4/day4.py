# dataclass and type hints (mypy)
# 
# ☐ 4.1 Turn a log entry into @dataclass class LogEntry with typed fields
#     timestamp: datetime,
#     level: str and
#     message: str.

# *** info ***
# with datacalss python automatically creates

# __init__()
# __repr__()
# __eq__()

# without dataclass you need to create classes like class Sensor:
    # def __init__(self, name, unit):
    #     self.name = name
    #     self.unit = unit

    # def __repr__(self):
    #     return f"Sensor(name='{self.name}', unit='{self.unit}')"




# ******** ACTUAL CODE *************

from dataclasses import dataclass, field
from datetime import datetime


# @dataclass(frozen=True)  # whenever we make frozen = true then once created will not change values of data member
# class Sensor():
#     ''' This is sensor class '''

#     timestamp : datetime
#     level : str
#     message : str = field(default_factory=str) # now each object will gets its own list

#     def myCustomMethod(self) -> str:
#         print("Inside my customMethod",self.level)
#         return "mystring"

# sensor1 = Sensor(datetime.now(),"INFO","Pressure is OK")

# sensor1.level = "ERROR"

# sensor2 = Sensor(datetime.now(),"WARNING")



# print(sensor1)
# print(sensor2)

# print(sensor2.myCustomMethod())

# ********** ACTUAL Code end *************


# ☐ 4.2 Add frozen=True and try to modify a field. What happens?  => done above



# ☐ 4.3 Add a @classmethod from_line(cls, line: str) -> "LogEntry" constructor that parses a log line.


class LogEntry():
    def __init__(self,name:str,unit:str):
        self.name = name
        self.unit = unit

    @classmethod
    def from_line(cls,line:str): # A class method receives cls , we can call this using class name
        name,unit = line.split(",")
        return cls(name,unit)   #here we are returning the object ot LogEntry class

myobj = LogEntry.from_line("Temp,celcius")
print(myobj.name)




# ☐ 4.4 Install mypy with
#     uv add --dev mypy,
#     run it on your code, and fix any type errors it reports.

# (week1) PS C:\ai-journey\weeks> uv run mypy .\src\
# src\week3\day1.py: error: Duplicate module named "day1" (also at "src\week2\day1.py")
# src\week3\day1.py: note: See https://mypy.readthedocs.io/en/stable/running_mypy.html#mapping-file-paths-to-modules for more info
# src\week3\day1.py: note: Common resolutions include:
# src\week3\day1.py: note:     a) using `--exclude` to avoid checking one of them,
# src\week3\day1.py: note:     b) adding `__init__.py` somewhere,
# src\week3\day1.py: note:     c) using `--explicit-package-bases` or adjusting `MYPYPATH`
# Found 1 error in 1 file (errors prevented further checking)
# (week1) PS C:\ai-journey\weeks> mypy .\src\week4\day4.py
# Success: no issues found in 1 source file
# (week1) PS C:\ai-journey\weeks> 