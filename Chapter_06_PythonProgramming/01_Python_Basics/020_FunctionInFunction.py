def f1():
    print("This is function f1")

    def f2():
        print("This is function f2 inside f1")

    f2()  # Calling the inner function f2
    
f1()  # Calling the outer function f1

----------------------------------

def outer_function():
    var1= 100
    
    def inner_function():
        var2=200
        print (var2)
        
    def inner_function2():
        ver1=300
        print(var1)
        
    inner_function()  # Calling the inner function inner_function
    inner_function2()  # Calling the inner function inner_function2

outer_function()  # Calling the outer function outer_function