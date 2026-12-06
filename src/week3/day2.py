# **** Exceptions

# 2.1 Write safe_float(s), which returns a float, or None when the string can't be converted.
#     Test it with "3.5", "abc" and "".

def safe_float(s):
   try:
       return float(s)
   except ValueError:
       #print(f"{s} Unable to convert into float")
       return None

# print(safe_float(3.5))
# print(safe_float("abc"))
# print(safe_float(""))



# 2.2 Open a file that doesn't exist and catch FileNotFoundError with a friendly message.

# try:
#     myfile = open("Anyfile.txt")
# except FileNotFoundError:
#     print("This file is not found")


# 2.3 Define your own class ParseError(Exception) and raise it from a parse_line() function
#     when a line has fewer than 4 fields.

class MyClass(Exception):
    pass

def parse_line():
    with open("data\\PracticeException.log") as my_file:        
            for line in my_file:
                split = line.split()
                print(len(split))
                try:
                    if (len(split)< 3):
                        raise MyClass ()
                #except MyClass: # this also works
                except MyClass as my:
                    print (f" type of caught exception is {type(my)}")

# parse_line()


# 2.4 Use try/except/else/finally in one function and print which block runs in each case.


def divide(x,y):
    rest = 0
    try:
        res = x/y
    except ZeroDivisionError:
        print("Zero division error")
    else:
        print("result is ", res)
    finally:
        print("Inside finally block")

#divide(2,1)
#divide(4,0)
divide("1","2")