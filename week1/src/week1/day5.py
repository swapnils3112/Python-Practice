
#  5.2 Write a number-guessing game. The program picks a random number from 1 to 100 using
# import random, then replies "higher" or "lower" to each guess until you get it right. Print the
# number of attempts at the end.
import random

def number_guess_game(num:int):
    user_num = 0;
    count = 0;
    while (num != user_num):
        user_num = int(input("Enter the number "))
        if (num > user_num):
            print("Guess number is Smaller than actual")
        else:
            print("Guess number is greater than actual")
        count +=1
    return count


num = random.randint(1,100)
total_count = number_guess_game(num)
print(f"Random number generated is {num} and total attempted count = {total_count}")