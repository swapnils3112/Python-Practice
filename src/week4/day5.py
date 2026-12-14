# Composition and duck typing

# 5.1 Write class Machine, which has a name and a list of sensors (composition), with a method health_report().


from dataclasses import dataclass ,field
from abc import ABC, abstractmethod


class Sensor(ABC):
    '''sensor class'''
    @abstractmethod
    def status(self):
        pass

@dataclass
class TempSensor(Sensor):
    name: str = field(default_factory=str)
    temp : str = field(default_factory=str)

    def status(self):
        print(f"name : {self.name} status = {self.temp}")

@dataclass
class PressureSensor(Sensor):
    name:str = field(default_factory=str)
    pressure:str = field(default_factory=str)

    def status(self):
        print(f"name : {self.name} status = {self.pressure}")

@dataclass(frozen=False)
class Machine:
    '''Machine class'''
    name:str = field(default_factory=str)
    sensor_list : list[Sensor] = field(default_factory=list)

    def health_report(self):
        for sensor in self.sensor_list:
            sensor.status()


my_machine = Machine("PALFINGER",[PressureSensor("pressure1","OK1"),TempSensor("temp1","Ok2"),PressureSensor("pressure2","Ok3")])
my_machine.health_report()


# 5.2 Write a function print_status(thing) that works with any object that has a status() method, even one that isn't a Sensor.

class MyOffice:
    def status(self):
        print("My office OK")

class Anything:
    def status(self):
        print("Anything is OK")

def print_status(my_any_var):
    my_any_var.status()  # this is nothing but duck typing in python here my_any_var not care about which type of object it is
                         # it only cares about the object has status() method or not

print_status(MyOffice())
print_status(Anything())

class Test:
    pass

#print_status(Test())  # AttributeError: 'Test' object has no attribute 'status'

# Duck typing is a Python feature where Python cares about what an object can do, not what type it is.

#The famous saying is:"If it walks like a duck and quacks like a duck, then treat it as a duck."



# 5.3 Define a Protocol called HasStatus and add it as the type hint for print_status. Check with mypy.

from typing import Protocol

class HasStatus(Protocol):
    def status(self)->str:
        pass

def printt_status(obj:HasStatus):
    print(obj.status())

class AnyClass():
    def status(self):
        return "OK"

class TestClass():
    def status(self):
        return "Running"

printt_status(AnyClass())
printt_status(TestClass())

