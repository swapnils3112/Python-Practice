# Dunder method

# ☐ 2.1 Add __repr__ and __str__ to Sensor. Print the object and compare the output with a list that contains it.

# ☐ 2.2 Add __len__ so that len(sensor) returns the number of readings.

# ☐ 2.3 Add __lt__, which compares sensors by their average, then sort a list of sensors.

# ☐ 2.4 Add __iter__, so that for r in sensor: works.

class Sensor:
    def __init__(self, name):
        self.name = name
        self.readings = []

    def __repr__(self): # when object used in list, tuple, dictionary
        return f"Sensor('{self.name}') my_repr"

    def __str__(self): # when print(object)
        return f"Sensor: {self.name} + custom "

    def __len__(self): # print len of the object 
        return len(self.readings) 

    def __lt__(self, other): # compare the two objects
        return self.average() < other.average()

    def __iter__(self): # make object iterable
        return iter(self.readings)

    def average(self):
        return sum(self.readings) / len(self.readings)

    def add(self,val):
        self.readings.append(val)

# useage of class

sensor1 = Sensor("temp")
sensor1.add(10)
sensor1.add(20)

print(sensor1) # whenever we try to print it will call __str__
print([sensor1])  #whenever we are print the object in list, tuple or dictionary it will call __repr__

print(len(sensor1)) # whenever you use len(object) it will call __len__

for readings in sensor1: # in this case it call __iter__
    print(readings)

sensor2 = Sensor("fanspeed")
sensor2.readings = [30,40]

print(sensor1 < sensor2) # __it__ used when compare the object






