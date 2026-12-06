from .console import my_console

def safe_float(s):
   try:
       return float(s)
   except ValueError:
       #print(f"{s} Unable to convert into float")
       return None

class MyClass(Exception):
    pass

def parse_line():
    #with open("data\\PracticeException.log") as my_file:
    with open("data\\sample.log") as my_file:        
            for line in my_file:
                split = line.split()
                #print(len(split))
                if split[2] == "ERROR": # this is excercise day 3.3
                    my_console.print(f"[red] {line}")
                else:
                    my_console.print(f"[blue] {line}")
                try:
                    if (len(split)< 3):
                        raise MyClass ()
                #except MyClass: # this also works
                except MyClass as my:
                    print (f" type of caught exception is {type(my)}")

if __name__ == "__main__":  # this means when we run this file then __name__ sets to main if we import this file as a package then __name__ sets to filename i.e. package name
    print("this is calling from File itself")
    parse_line()