# Functions
#4.1 Write is_prime(n: int) -> bool and use it to print all primes below 50.
# 17 / 88
# ☐ 4.2 Write stats(numbers: list[float]) -> tuple[float, float, float] that returns (min, max,
# average) without using the built-in min, max or sum. Unpack the result: python lo, hi, avg =
# stats([12.5, 40.0, 7.25, 33.0]) # 7.25 40.0 23.1875
# ☐ 4.3 Write format_reading(value, unit="bar", precision=1) and call it three ways: with positional
# arguments only, with a keyword unit="psi", and with precision=3.
# ☐ 4.4 (thinking question): run this and explain the output in one comment: python def
# add_item(item, bucket=[]): bucket.append(item) return bucket print(add_item(1));
# print(add_item(2)


# 4.1 WAP for prime number 

# def is_prime(n: int) -> bool:
#     """ this is prime number function"""
#     for i in range(1,n):
#         for j in range(2,i):
#             if n % j == 0 :
#                 return False;    
#     return True

# num = int(input("Enter the number "))
# if is_prime(num):
#     print(f"Number {num} is prime")
# else:
#     print(f"Number {num} is not prime")


# **************************4.2  ***************************
# Write stats(numbers: list[float]) -> tuple[float, float, float] that returns (min, max,
# average) without using the built-in min, max or sum. Unpack the result: python lo, hi, avg =
# stats([12.5, 40.0, 7.25, 33.0]) # 7.25 40.0 23.1875

# def stats(numbers:list[float]) -> tuple[float,float,float]:  # def stats(numbers): 
#     add = 0.0
#     min = numbers[0]
#     #print(type(min))
#     max = numbers[0]
#     for num in numbers:
#         if num < min :
#             min = num
#         if num > max :
#             max = num
#         add += num
#     avg = add / len(numbers)
#     return min,max,avg  # here we are returning the tuple

    

# result = stats([12.5, 40.0, 7.25, 33.0]) 

# #print(result[0]) # we can print tuple as index but we can not change the value of tuple


# print(result) 

# min,max,avg = stats([25.5, 26.8, 55.5, 38.6, 43.4]) # this is called tuple unpacking similary we can use same syntax for list

# print(f"min = {min} max = {max}  avg = {avg}")

        ## result[0] = 20.0 # this will give the error  because we can not change the tuple value , tuples are immutable
                        # one way to change the tuple value is convert them into list, change the value and convert back to tuple

                    # person = ("Swapnil", 39)
                    # temp = list(person)
                    # temp[1] = 40

                    # person = tuple(temp)

                    # print(person)

        # Tuple
        #return ("Swapnil", 39)  # anything inside circular bracket is tuple

        # List
        #return ["Swapnil", 39]   # anything inside the square bracket is a list  
        #        

#****************************4.3**************************

#  Write format_reading(value, unit="bar", precision=1) and call it three ways: with positional
# arguments only, with a keyword unit="psi", and with precision=3.

# def format_reading(value, unit ="bar", precision=1) : 
# #def format_reading(value: int, unit : str ="bar", precision: int =1) -> None:
# #def format_reading(value: int, unit ="bar", precision = 1) :
#     print("type(value)", type(value))
#     print(f"value = {value} unit = {unit}  precision = {precision}")
#     pass

# #format_reading(10)
# format_reading(10,"pressure", 20) # this is valid
# format_reading(11.11) # this is valid
# format_reading(10,precision=10) # this is valid
# #format_reading(unit=20) // this is invalid

## **************************************************************************

#Important warning: The default value is evaluated only once. 
# This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes.
#  For example, the following function accumulates the arguments passed to it on subsequent calls:

# def f(a, L=[]):
#     L.append(a)
#     return L

# print(f(1))
# print(f(2))
# print(f(3))


##   ->>>>>   This will print

# [1]
# [1, 2]
# [1, 2, 3]
#  --- >>>>> If you don’t want the default to be shared between subsequent calls, you can write the function like this instead:

# def f(a, L=None):
#     if L is None:
#         L = []
#     L.append(a)
#     return L

###************************************************************************


# ********************************** 4.4 ********************************** 
# (thinking question): run this and explain the output in one comment: python def
# add_item(item, bucket=[]): bucket.append(item) return bucket print(add_item(1));
# print(add_item(2))

def add_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
print(add_item(1))
new_bucket = []
print(add_item(2,new_bucket))
print(add_item(3))