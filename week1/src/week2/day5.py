# comprehenision

# ☐ 5.1 Use a list comprehension to get the squares of the even numbers from 1 to 20.


squares  = [num**2 for num in range(1,20) if num%2==0]

print(squares)

# ☐ 5.2 Use a dict comprehension to build {name: len(name)} for ["pump", "valve", "cylinder"].

dct = {name:len(name) for name in ["pump","valve", "cylinder"]}

print(dct)

# ☐ 5.3 Use a comprehension with if to keep only the readings in the normal range (50–200) from Monday's list readings = [120, 135, 98, 210, 175, 88, 240] 

readings = [120, 135, 98, 210, 175, 88, 240]
lst = [l for l in readings if l >=50 and l <=200]

print(lst)


# ☐ 5.4 Flatten [[1, 2], [3, 4], [5]] to [1, 2, 3, 4, 5] using a nested comprehension.

main_lst =  [[1, 2], [3, 4], [5]]

lst = [l for temp in main_lst for l in temp]

print(lst)