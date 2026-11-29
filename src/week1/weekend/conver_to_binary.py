# to_binary(n) written by hand, compared with bin(n) 10 → "1010"

# def to_binary(num):
#     bin_num = bin(num)
#     print(type(bin_num))
#     print(bin_num[2:])

# num = int(input("Enter the number "))
# to_binary(num)


def to_binary(n):
    if n == 0:
        return "0"

    binary = ""

    while n > 0:
        remainder = n % 2
        binary = str(remainder) + binary
        n = n // 2

    return binary

print(to_binary(10))
print(to_binary(7))
