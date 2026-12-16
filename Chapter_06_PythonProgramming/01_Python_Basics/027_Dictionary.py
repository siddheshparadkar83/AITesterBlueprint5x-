myDict={
    "name":"Siddhesh",
    "age":25,
    "City":"Pune",
    "Role":"SDET"
}

print(myDict)
print(myDict["name"])
print(myDict["Role"])

# change value

myDict["Role"]="Manager"
print(myDict)

# iterate over the dictionary
for key,value in myDict.items():
    print(key,value)

# check if key is present in the dictionary
print("name" in myDict)


#=======================================================

# Nested Dictionary

Stud_01={
    "name":"Siddhesh",
    "age":25,
    "role":"SDET",
    "address": {
        "country":"IND",
        "state":"MH"
    }
}

stud_02={
    "name":"John",
    "age":30,
    "role":"Manager",
    "address": {
        "country":"USA",
        "state":"CA"
    }
}

# club two dictionaries into one dictionary
stud_main =[Stud_01,stud_02]
print (stud_main)

# access first list from the first dictionary

print(stud_main[0])
print(stud_main[0]["name"])