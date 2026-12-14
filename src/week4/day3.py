# Inheritence and abstract class

# ☐ 3.1 Create an abstract Sensor with an abstract method status() -> str.
#     Subclass it as PressureSensor (CRITICAL above 200 bar)
#     and TemperatureSensor (CRITICAL above 90 °C).

from abc import ABC, abstractmethod


class Sensor(ABC):
    @abstractmethod
    def status(self):
        pass # do nothing

class TempSensor(Sensor):
    def __init__(self,temp):
        self.temp = temp
    def status(self):
        if self.temp > 90:
            print("Critical temp")
        else:
            print("Normal temp")

class PressureSensor(Sensor):
    def __init__(self, speed):
        self.speed = speed
    def status(self):
        if self.speed > 200:
            print("Critical pressure")
        else:
            print("Norma pressure")

# ☐ 3.2 Put different sensor types in one list and call status() on each one (polymorphism).

mylist = [TempSensor(40),PressureSensor(201),TempSensor(95),TempSensor(45),PressureSensor(150)]

for sensor in mylist:
    sensor.status()

# ☐ 3.3 Check that instantiating the abstract class raises TypeError.

try:
    s= Sensor() # we can not instanstiate the abstract class this gives the error
except TypeError as e:
    print(e)
