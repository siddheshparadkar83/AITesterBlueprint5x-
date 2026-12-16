my_list=[1,2,3,4,5] # list with 5 elements

my_list[1]="Siddhesh" # change the value of the second element in the list
print(my_list)  # print the updated list
print(len(my_list)) # print the length of the list

for element in my_list:
    print(element) # print each element in the list
    
#append() method is used to add an element at the end of the list
my_list.append("Paradkar") # add "Paradkar" to the end of the list
print(my_list) # print the updated list

#extend() method is used to add multiple elements at the end of the list
my_list.extend(["QA","SDET"])
print(my_list) # print the updated list

#insert() method is used to add an element at a specific index in the list
my_list.insert(2,"Python") # add "Python" at index 2
print(my_list) # print the updated list

#copy() method is used to create a copy of the list
my_list_copy=my_list.copy()
print(my_list_copy)
print(my_list)


#pop() method is used to remove an element from the list at a specific index
squares=[1,2,3,4,5,6]
print(squares)
squares.pop(5)
print(squares)
                

numbers= [10,20,30,20,40]
print(numbers.index(20))
print(numbers.count(20))

#max ,min,sum functions
print(max(numbers))
print(min(numbers))
print(sum(numbers))

#check if value is present in the list
print("apple" in numbers)
print(20 in numbers)

#sort() method is used to sort the list in ascending order
numbers.sort()
print(numbers)

#sort() method is used to sort the list in descending order
numbers.sort(reverse=True)
print(numbers)

#delete an element from the list using del statement
del numbers[0] 
print(numbers)