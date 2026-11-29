# sets

# set is unorder collection with no duplicate element

# to create an empty set you have to use set() however you can use the {} with element to create set

basket = {'apple', 'orange','mango','apple','orange'} # you can add duplicates but ultimately set will remove automatically. It will not give you the error

# ---> so the differance between initialization of set  and dictniory is in dict we will use colon : to make key value pair 

# print(basket) # it only print unique

# print(type(basket))

# set object supports the matematical calculation like +, - , &, | , ^ 


#4.1 Given yesterday's codes {"E101", "E202", "E404"} and today's {"E101", "E303"}, print which codes are new today,
#  which have been resolved, and which appear on both days.

# yday =  {"E101", "E202", "E404"} 
# today = {"E101", "E303"}

# diff = today - yday

# print(diff)


# 4.2 Remove duplicates from [3, 1, 3, 2, 1] while keeping the original order. Expected: [3, 1, 2]. Hint: dict.fromkeys().

# l1  = [3, 1, 3, 2, 1]


# res = list(dict.fromkeys(l1))

# print(res)



# 4.3 Time x in my_list against x in my_set for a million items using timeit. Write down what you see and why.

from timeit import timeit

my_list = list(range(1000000))
my_set = set(my_list)

x = 999999

list_time = timeit(lambda: x in my_list, number=100)
set_time = timeit(lambda: x in my_set, number=100)

print(f"List: {list_time:.6f} seconds")
print(f"Set : {set_time:.6f} seconds")











#===========================

# fruits = [{'apple', 'avocado', 'apricot'}, {'banana', 'blueberry'}]
# print(type(fruits))
# # for fruit in fruits:
# #     # print(type(fruit))
# #     # print(fruit)


# # we can only add the 


# fr = {fruit for group_set in fruits for fruit in group_set}
# print(fr)


# revise the hashable and not hashable stuff

# inshort :
# hashable mean the value will not change i.e. immutable objects 
# str         ✅
#int         ✅
# float       ✅
# tuple       ✅ (if contents are hashable)
# frozenset 
# not hashable mena value will change 
# list        ❌
# dict        ❌
# set         ❌