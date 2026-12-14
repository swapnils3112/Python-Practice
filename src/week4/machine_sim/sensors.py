from abc import ABC, abstractmethod
import random


class Sensor(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def read(self):
        pass


class PressureSensor(Sensor):
    def read(self):
        return round(random.gauss(100, 5), 2)


class TemperatureSensor(Sensor):
    def read(self):
        return round(random.gauss(70, 3), 2)


class HydraulicFlowSensor(Sensor):
    def read(self):
        return round(random.gauss(50, 4), 2)