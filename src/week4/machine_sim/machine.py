# Build a machine_sim/ package with:

# Sensor (abstract), plus PressureSensor, TemperatureSensor and HydraulicFlowSensor
# a Machine class that holds the sensors
# a simulate(steps) method that generates random readings with random.gauss and sometimes injects a fault

import random


class Machine:
    def __init__(self):
        self.sensors = []

    def add_sensor(self, sensor):
        self.sensors.append(sensor)

    def simulate(self, steps):
        for step in range(1, steps + 1):
            print(f"\n--- Step {step} ---")

            for sensor in self.sensors:
                value = sensor.read()

                # 10% chance of a fault
                if random.random() < 0.10:
                    value = "FAULT"

                print(f"{sensor.name}: {value}")

    