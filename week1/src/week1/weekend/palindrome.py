 #is_palindrome(s), ignoring case and spaces "Never odd or even" →True


def check_string_is_palindrome(word:str):    
    word = word.upper()
    word = word.replace(" ","")
    new_word = word[::-1]
    if (word == new_word):
        return True
    else:
        return False

if check_string_is_palindrome(input("Enter the string ")):
    print("Palindrome")
else:
    print("Not Palindrome")

