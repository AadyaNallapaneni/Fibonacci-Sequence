
def fibonacci(n):
    # Base cases
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

terms = int(input("How many terms? "))

print("Fibonacci sequence:")
for i in range(terms):
    print(fibonacci(i))