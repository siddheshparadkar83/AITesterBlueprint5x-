# Set - Collection of unique elements
# does not allow duplicates

my_set={1, 2, 3,4, 4, 5} # set with 5 elements
print(my_set)

# convert list to set
list=[22.5,33,44,55,66,77,88,99,22.5]
my_set=set(list)
print(my_set)

# union of two sets
set1={1,2,3,4,5}
set2={4,5,6,7,8}
set3=set1.union(set2)
#set3=set1|set2
print(set3)

#intersection of two sets
set1={1,2,3,4,5}
set2={4,5,6,7,8}
#set3=set1.intersection(set2)
set3=set1&set2
print(set3)
print (set1-set2) # displays all the items in set1 that are not in set2
print (set2-set1) # displays all the items in set2 that are not in set1
print (set1.difference (set2)) # displays all the items in set1 that are not in set2
print (set2.difference(set1)) # displays all the items in set2 that are not in set1