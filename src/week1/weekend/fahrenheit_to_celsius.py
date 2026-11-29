# fahrenheit_to_celsius and its reverse, with a round-trip check c2f(f2c(98.6)) == 98.6 (approximately)

def f2c(fahrenheit: float)->float:   
    #print((fahrenheit - 32) * 5 / 9)
    return (fahrenheit - 32) * 5 / 9

def c2f(celsius: float):
    return (celsius * 9 / 5) + 32

print(c2f(f2c(98.6)))