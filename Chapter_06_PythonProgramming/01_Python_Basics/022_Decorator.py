# Decorator in Python is a design pattern that allows you to modify 
# the behavior of a function or class. Decorators are often used to 
# add functionality to existing code in a clean and readable way.

def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")
    
say_hello()  # Apply the decorator to the function
    
----------------------------------------------------------------------
def before_after_test_execution(func):
    def wrapper():
        print("Before Execution")
        func()
        print("After Execution")
    return wrapper

@before_after_test_execution  
def test_ui():
    print("This is my UI Test Execution")
    
test_ui()  # Call the test_ui function to execute its code


-----------------------------------------------------------------------

import time

def time_decor(func):
    def wrapper():
        start_time = time.time()  # Record the start time
        func()
        end_time = time.time()  # Record the end time
        execution_time = end_time - start_time  # Calculate the execution time
        print(f"Execution Time: {execution_time} seconds")
    return wrapper

def print_logs(func):
    def wrapper():
        print("start logs")
        func()
        print("end logs")
    return wrapper

@time_decor
@print_logs
def test_ui():
    print("This is my UI Test")
    
test_ui()  # Call the test_ui function to execute its code