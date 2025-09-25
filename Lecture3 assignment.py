# WAP to ask the user to enter names of their 3 fav movies & store them in a list

Element1 = input("Enter your first fav movie")
Element2 = input("Enter your sec fav movie")
Element3 = input("Enter your third fav movie")
List = [Element1, Element2, Element3]
print(List)

# or

List_1 = []
mov1= input("Enter your first fav movie")
mov2 = input("Enter your sec fav movie")
mov3= input("Enter your third fav movie")

List_1.append(mov1)
List_1.append(mov2)
List_1.append(mov3)

# print(List_1)

# WAP if list contains palindrome of elements

List1 = [1, "abc", "abc", 1, 2]
List2 = List1.copy()
List3= List2.reverse()
if (List1==List2):
    print("List is palindrome")
else:
    print("List is not palidrome")


# WAP to count the number of students with the grade "A" in following tuple
# ["C", "D", "A","A","B", "B", "A"]
# store the above values in list and sort them from "A" to "D"

Grade = ("C", "D", "A","A","B", "B", "A", "E", "A")
print("Number of students with A grade are " , Grade.count("A"))

List_grade = ["C", "D", "A","A","B", "B", "A", "E", "A"]
print("Sort the grade",List_grade.sort(), List_grade)