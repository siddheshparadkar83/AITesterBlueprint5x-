def desecending_factorial(n):
    
        result = 1
        for i in range(n, 0, -1):
            result = result * i
        return result

n=int(input("Enter a number: "))
print("The desecending factorial of", n, "is", desecending_factorial(n))