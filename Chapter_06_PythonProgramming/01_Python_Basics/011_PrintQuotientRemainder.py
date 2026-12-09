num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
#quotient=num1//num2
#remainder=num1%num2
quotient, remainder = divmod(num1, num2)
print("The quotient of", num1, "and", num2, "is", quotient)
print("The remainder of", num1, "and", num2, "is", remainder)
