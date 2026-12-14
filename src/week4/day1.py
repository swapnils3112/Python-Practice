# class 
# 1.1 Write class Sensor with name, unit and _readings (a list), plus the methods add(value) and average().


# 1.2 Add a class attribute count that tracks how many sensors have been created.
#  Show the difference between a class attribute and an instance attribute.


# 1.3 Make _readings effectively read-only from outside the class by storing it as _readings and 
# exposing it through a @property.

class Sensor:

    count = 0 # this is class variable # excercise 1.2

    def __init__(self,name,unit):
        self.name = name
        self.unit = unit
        self._readings=[]
        Sensor.count += 1

    def add(self,value):
        self._readings.append(value)

    def average(self):    
        if self._readings :
            return sum(self._readings)/len(self._readings)
    @property
    def readings(self):
        return tuple(self._readings)

sensor1 = Sensor("temp","Celcius")
sensor1.add(10)
sensor1.add(20)

sensor2 = Sensor("fan speed","m/s")

print("Average",sensor1.average())

print(f"Total {Sensor.count} sensors created")

print(sensor1.readings)


