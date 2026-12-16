def greet(): #define a function named greet
    print("Hello, welcome to Python programming!")
    
greet() # call the function greet to execute its code

------------------------------------------------------------

# main funcion in python

def main():
    print("This is the main function.")
    
if __name__ == "__main__": # check if the script is being run directly
    main() # call the main function
 
--------------------------------------------------------------   
# Funtion with parameters
def greet_person(name): # parameter name is passed to the function greet_person
    print(f"Hello, {name}! Welcome to Python programming!")
    
greet_person("Siddhesh") # call the function greet_person with the argument "Siddhesh"

-------------------------------------------------------------

def sum_numbers(a,b):
    return a+b

result=sum_numbers(5,10)
print(result)

----------------------------------------------------------

#Default Parameter Values
def greet_by_names(name="QA"):
    print("Hello,",name)
  
greet_by_names()  
greet_by_names("Siddhesh") # call the function with an argument

-------------------------------------------------------------

def operations(a,b):
    return a+b,a-b,a*b,a/b

sum,sub,mul,div=operations(10,5) # unpacking the returned values into separate variables
print("Sum:",sum)
print("Subtraction:",sub)
print("Multiplication:",mul)
print("Division:",div)

-------------------------------------------------------------

def display_name_role(name,role):
    print(name,role)
    
display_name_role(role="QA",name="Siddhesh")
display_name_role("Pramod","SDET")


---------------------------------------------------

def sum_of_three(a=1,b=2,c=3):
    return a+b+c
result1=sum_of_three(10,20,30)
print("Sum of three numbers:",result1)

result2=sum_of_three(2,3)
print(result2)

result3=sum_of_three(1,2,3)
print(result3)

result4=sum_of_three(b=5,c=10,a=15)
print(result4)

----------------------------------------------------

def make_pizza(*toppings): # '*toppings' allows for infinite arguments
    print(toppings)
    
one=make_pizza("pepperoni")
two=make_pizza("mushrooms","green peppers","extra cheese")
three=make_pizza("bacon","pineapple","onions","spinach")

----------------------------------------------------------
#lamda function

# Normal function
def add(a, b):
    return a + b

# Same thing as a lambda
add = lambda a, b: a + b

print(add(3, 5))   # 8