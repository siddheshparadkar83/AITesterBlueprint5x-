for i in range(0,10):
    if i==5:
        print("Found 5!")
    else:
        print(i)
        
for i in range(0,10):
    print(i)
    if i==5:
        print("Found 5!")
        break
    
for i in range(0,10):
    if i==5 or i==6:
        print(i)
    else:
        pass #do nothing
    
for number in range(101):
    if number%2==0:
        continue #skip the even numbers
    else:
        print(number) #print the odd numbers
        
# functions have the concept of pass, but cannot use continue or break.
# The pass statement is used as a placeholder for future code. 
# When the pass statement is executed, nothing happens, 
# but you avoid getting an error when empty code is not allowed.