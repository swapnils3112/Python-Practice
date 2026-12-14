from dataclasses import dataclass


@dataclass
class LogEntry:
    date: str
    time: str
    level: str
    message: str

    @classmethod
    def from_line(cls, line: str) -> "LogEntry": # here we can not force python return 
        parts = line.strip().split(maxsplit=3)

        return cls(
            date=parts[0],
            time=parts[1],
            level=parts[2],
            message=parts[3]
        )    

