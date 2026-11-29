# Sum of the digits of an integer 9875 → 29

def sum_of_digits(str_num):
    num = 0
    for c in str_num:
        num += int(c)
    return num

user_num = input("Enter the number")
res = sum_of_digits(user_num)
print(res)


#print(sum_of_digits(input("Enter the number")))

