a=int(input("Enter First number: "))
b=int(input("Enter Second number: "))

print("Before swapping: a =", a, "b =", b)
def swap_two_numbers(a,b):
    a=a+b
    b=a-b
    a=a-b
    return a, b
a,b=swap_two_numbers(a,b)
print("After swapping: a=",a,"b=",b)