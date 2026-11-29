# List and slicing 

# ***************  1.1 ************************
# Given readings = [120, 135, 98, 210, 175, 88, 240] , print the first 3 items, the last 2, every
# second item, and the list reversed, all using slicing.


# def readList(lst:[]):
#     print(lst[0:3])  #print the first three elements from the list 
#     print(lst[len(lst) -2 : len(lst)]) # print last 2
#     print(lst[::2]) # print every second item  ##  list[start:stop:step]
#     print(lst[::-1]) # reverse

# readings = [120, 135, 98, 210, 175, 88, 240]
# readList(readings)





# ********************1.2******************************
#  Run a = [1, 2, 3]; b = a; b.append(4); print(a) . Then repeat with the difference in one comment.

# a = [1,2,3]
# b = a  # this is copying the reference now b and a pointing to same memory location
# b.append(4)

# print(a) 

# a.append(5)

# print(b)

# b.remove(3)

# print(a)

# ************** 1.3 *********************
# Sort readings in two ways: with b = a.copy() . Explain sorted() , which returns a new list, and with .sort() , which
# changes the list in place. Then sort descending with reverse=True. Expected: [240, 210, 175, 135,120, 98, 88] 

# a = [120, 135, 98, 210, 175, 88, 240]

# b = a.copy() # here it makes a shallow copy so a and b are independent
# b.append( 500)
# print(a) 

# sorted_reading = sorted(b)

# print(sorted_reading)


#################################

# readings = [120, 135, 98, 210, 175, 88, 240]

# # Using sorted() - returns a NEW list
# b = readings.copy()
# sorted_readings = sorted(b)

# reverse_sorted_reading = sorted(b, reverse=True)

# print("Original list:", readings)
# print("New sorted list:", sorted_readings)
# print("reverser_sorted_",reverse_sorted_reading)
# print("b after sorted():", b)



# ☐ 1.4 Remove every reading above 200 without modifying the list while looping over it. Hint: build
# a new list.

readings = [120, 135, 98, 210, 175, 88, 240]


new_list = [x for x in readings if x < 200]  # this is comprenhision (short form) of below
        # for x in readings:
        #     if x > 200:
        #         new_list.append(x)

print(new_list)