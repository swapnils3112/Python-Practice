#fibonacci(n), which returns the first n numbers as a list 7 → [0, 1, 1, 2, 3, 5,8]

def fibonacci(num : int):
    n = 0 
    m = 1 
    res = 0
    for t_num in range(num):
        print(res, end=" ")
        res = m + n        
        m = n
        n = res
        

num = int(input("Enter the Number"))
fibonacci(num)
