#Caesar cipher encrypt(text, shift) and decrypt "abc", 3 → "def"


org_str = "abcdefghijklmnopqrstuvwxyz"

def encrypt(my_str,var):
    newstr = ""
    shift = 0
    for c in my_str:
        index_shifting = org_str.find(c) + var
        if (index_shifting > 25):
            shift = index_shifting - 25
        else:
            shift =  index_shifting
        newstr = newstr + org_str[shift]
    return newstr
    

mystr = input("Enter the string for Encryption ")
decrypted_string = encrypt(mystr,4)
print(decrypted_string)