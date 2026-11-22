#day 2 string and its uses

# write a program to accept a name from user and print its length

# name = input("Enter you name ")

# print("Entered name length is ", len(name))



# WAP to count the number of $ in the string

# countstring = input ("Enter the string with $")

# print (f"count of th $ is {countstring.count('$')}")

#  Given code = "ERR-0x1F4A-HYDRAULIC", print:
# the length of the string
# the first 3 characters (ERR)
# the last 9 characters (HYDRAULIC)
# the hex part (0x1F4A), using .split("-")
# the hex part converted to decimal (8010), using int(x, 16)

code = "ERR-0x1F4A-HYDRAULIC"

# E R R - 0 x 1 F 4 A  -   H   Y   D   R   A   U   L   I   C
# 0 1 2 3 4 5 6 7 8 9  10  11  12  13  14  15  16  17  18  19
#  . . . . . . . .. .  -10 -9  -8  -7  -6  -5  -4  -3  -2  -1

print (f"Length of code is {len(code)}")

print ("first 3 character are ",code[:3]) # it will star from first to third you can write code[0:3]

print(f"last 9 chacters are {code[-9:]}") # 

hexval_list = code.split("-") # it split the string and return the list and output is ['ERR', '0x1F4A', 'HYDRAULIC']

hexval = hexval_list[1] # here we stored the first value of list i.e. 0x1F4A

print("hex part is ",hexval) # here we are printing the first value of list i.e. 0x1F4A

hex_to_decimal = int(hexval,16)

print("hex to decimal is ",hex_to_decimal)

# reverse the string

str = 'Swapnil'
str = str[-1:-8:-1] # # str[start : stop : step] here step -1 means start from backward
print("reverse string is",str)  