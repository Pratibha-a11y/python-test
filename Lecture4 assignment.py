
# Dictionary and related methods
info = {
    "Name": "Pratibha",
    "Subject" : ["Python", "Java", "SQL"],
    "topics" : ("dict" , "Set"),
    "marks": 98
}

print (type(info))

# info["Name"]= "Sood"
# print(info["Name"])

info["Surname"]= "Sood"
print(info)

nested_dict={

    "Full name": "Rahul",
    "Subject":
    {
        "Maths": 98,
        "English": 99,
        "Hindi": 90,

    },

    "Height": 5.6
}
print(nested_dict["Subject"]["Hindi"])

print(nested_dict.keys())
print(nested_dict.values())
print(nested_dict.items())
print(len(nested_dict))
print(nested_dict.get("Full name"))
nested_dict.update({"city": "Kalka", "State": "Haryana"})
print(nested_dict)

Sets
Set = {1,2,3,4, "Hello", 7, 6,5,4,3,2}
print(type(Set), Set)
print(len(Set))
# #empty set
collection= set()
print(type(collection))
Set.add(9)
Set.remove(2)
# Set.clear()
Set.pop()
Set.add((0,9,7,4))
print(Set)

Set1= {"Hello", "Python","abc",1,2,3,4}
print(Set.union(Set1))
print(Set.intersection(Set1))

# WAP  to store below word and meaning to a dictionary
Dict_1 ={
    "Table": ["a piece of furniture", "List of facts and figures"],
    
    "Cat": "a small animal"
}
print(Dict_1)

# WAP you are given a list of subjects for students. Assume one classroom is required for 1 subject. How many classrooms are needed by all students
# Python, java, C++, python, javascript, java, python, java, C++, C
Set_class= {"Python", "java", "C++", "Python", "javascript", "java", "Python", "java", "C++", "C"}
print(len(Set_class))

# # WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with any empty dictionary and add one by one. Use subject name as key & marks as value

Dict_marks ={} 
a= int(input("Enter english marks:"))
Dict_marks.update({"English": a})

b= int(input("Enter hindi marks: " ))
Dict_marks.update({"Hindi": b})

c= int(input("Enter Maths marks:" ))
Dict_marks.update({"Maths": c})

# Dict_marks[ "English"]= 67
# Dict_marks[ "Hindi"]= 78
# Dict_marks["Maths"]= 90

print(Dict_marks)

# figure out a way to store 9 & 9.0 as seprate value in the set 

Set_store ={9, "9.0"}

Set_store2 = {
    ("float" , 9.0),
    ("int" , 9)
}

print(Set_store)
print(Set_store2)