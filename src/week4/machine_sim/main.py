from sensors import (
    PressureSensor,
    TemperatureSensor,
    HydraulicFlowSensor,
)
from machine import Machine


machine = Machine()

machine.add_sensor(PressureSensor("Pressure"))
machine.add_sensor(TemperatureSensor("Temperature"))
machine.add_sensor(HydraulicFlowSensor("Hydraulic Flow"))

machine.simulate(10)