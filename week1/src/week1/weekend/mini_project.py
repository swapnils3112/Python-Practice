# Mini-project: a menu-driven unit converter (bar↔psi, °C↔°F,
# km↔miles) that loops until the user chooses q

def bar_to_psi():
    print("\n\n Welcome to bar to psi conversion \n \n ")

def celcius_to_farenhit():
    print("\n\n Welcome to celcius to farenhit conversion \n\n")

def km_to_miles():
    print("\n\n Welcome to km to miles conversion\n\n")



while True:
    print("**********Unit Converter*****************")
    choice =  input("\
                    1. BAR to PSI \n \
                    2. Celicus to Farenhite \n \
                    3. KM to Miles \n\
                    Enter your choice  ")

    if choice == 'q' or choice == "Q":
        break;

    match int(choice):
        case 1:
            bar_to_psi()
        case 2:
            celcius_to_farenhit()
        case 3:
            km_to_miles()
        case _:
            print("Invalid choice")