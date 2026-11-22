# conditional statement

# ☐ 3.1 FizzBuzz from 1 to 30: print Fizz for multiples of 3, Buzz for multiples of 5, FizzBuzz for
# multiples of both, and the number otherwise.
# ☐ 3.2 Write a pressure classifier. Read a value in bar and print:
# < 50 → LOW
# 50–200 → NORMAL
# > 200 → CRITICAL
# negative input → INVALID SENSOR VALUE
# ☐ 3.3 Use a while loop to count how many times you can halve 1000 (integer division) before it
# reaches 0. Expected answer: 10.
# ☐ 3.4 Loop over "hydraulic crane" and count the vowels without using .count(). Expected
# answer: 6.

# 3.1 WAP for FIzzBuzz

# num = int(input("Enter a Number "))

# if (num % 3 == 0 and num % 5 == 0 ):
#     print("FizzBuzz")
# elif (num % 3 ==0 ):
#     print("Fizz")
# elif (num % 5 == 0):
#     print("Buzz")
# else :
#     print("Neighther divisable of 3 nor 5")
 
# ***************  3.2 Pressure classifier *****************

# pressure = int(input("Enter the pressure"))

# if (pressure < 50 and pressure >= 0):
#     print("low")
# elif (pressure <=200 and pressure >= 50):
#     print("normal")
# elif ( pressure > 200):
#     print("critical")
# else:
#     print("invalid input")

# ******************* 3.3 half using while loop *******************

# Use a while loop to count how many times you can halve 1000 (integer division) before it
# reaches 0. Expected answer: 10.

number = 1000 
count = 0 
while (number > 0):
    number = int(number / 2)
    #print("number = ",number)
    count += 1
print (f"100 can be divided {count} many times")

# *********************** 3.4 count vowels using for loop **************************

#Loop over "hydraulic crane" and count the vowels without using .count(). Expected answer is 5

str = "hydraulic crane"
count = 0 
for s in str:
    if (s =='a' or s == 'i' or s== 'e' or s == 'o' or s == 'u'):
        print(s)
        count += 1

print("total vowels is ", count)