def factorial(n):
    if n ==1:
        return 1
    
    else:
        return n * factorial(n-1)

n = 12   
print(f"Factorial of {n} : {factorial(n)}")