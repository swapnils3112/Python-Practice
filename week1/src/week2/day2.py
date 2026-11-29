# ******************** tuples  and unpacking ***********************

# 2.1 Store a sensor reading as ("valve_3", 182.5, "bar") and unpack it into three variables.



# def store_sensor_value(user_input:str):
#     valve_value = user_input.split(sep=",")
#     tuple_value =(valve_value[0], valve_value[1], valve_value[2])
#     return tuple_value 


# user_input = input("Enter the sensor values in format of 'valve' '182' 'bar' " )
# result = store_sensor_value(user_input)

# stored_valve_value , stored_pressure_value , stored_pressure_type = result  # this is called tuple unpacking

# print(stored_valve_value)
# print(stored_pressure_value)
# print(stored_pressure_type)


# ***************** 2.2 *********************
#  Use enumerate() to print 1: valve_1, 2: valve_2, and so on from a list of names, starting the count at 1.


#enumerate() is a built-in Python function that adds a counter to an iterable (such as a list, tuple, or string).

#enumerate(iterable, start=0)
#iterable → list, tuple, string, etc.
#start → starting value of the counter (default is 0).

# Notice that enumerate() produces tuples (index, value), which is why we can unpack them:

t_values = ("valve_1", "valve_2")

# for x in enumerate(t_values):
#     print(x)

# for x in enumerate(t_values,start=1):
#     print(x)



# ☐ 2.3 Use zip() to pair:  names = ["v1", "v2", "v3"]  values = [120, 95, 210] and print each pair. What happens if one list is shorter?


# zip() is a built-in Python function that combines elements from two or more iterables (lists, tuples, strings, etc.) position by position

#Think of it like a zipper on a jacket: if one side ends, the zipper can't continue.


names = ["v1", "v2", "v3"]
values = [120, 95, 210]



# for n,v in zip(names,values):
#     print(n , v)

# OR 

#print(list(zip(names, values)))

#A quick memory trick:
#enumerate() = number the items
#zip() = pair the items


# ☐ 2.4 Use star-unpacking: first, *middle, last = [10, 20, 30, 40, 50]

# Print each variable.

#      * (star-unpacking) → collect the remaining items into a list

first, *middle, last = [10,20,30,40,50]

print(first)
print(middle)
print(last)

first, *rest = [10,20,30,40,50]

print(first)
print(rest)

# ***********

sensor = ("valve_3", 182.5, "bar")

name, *reading = sensor

print(name)
print(reading)