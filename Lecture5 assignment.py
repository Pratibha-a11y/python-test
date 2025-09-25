# Print numbers from 1 to 100 (while loop)

i = 1
while i<=100:
    print(i)
    i+=1

# Print numbers from 100 to 1   (while loop)
j= 100
while j>=1:
    print(j)
    j-=1 

# Print a multiplication table of a number n
n= int(input("Enter any number:" ))
k=1
while k<=10:
    t= n * k
    print(t)
    k+=1

#Print the elements of the following list using a loop

List = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
l=0
while l<=len(List)-1:
    print(List[l])
    l+=1

# Search of a number x in the tuple using while loop
tup= (1,4,9,16,25, 36, 49, 64, 81, 100)
x = int(input("enter the number you want to search: "))
m = 0

while m<=len(tup)-1:
    if (x == tup[m]):


        print("Number matched at index", m)
    m+=1

      

# print the elements of the following list using a for loop
List_sample= [1,4,9,16,25,36,49,64,81,100]

for val in List_sample:
    print(val)

# Serach for a number x in the tuple using for loop
tup_sample= (1,4,9,16,25, 36, 49, 64, 81, 100)
x= 648
for el in tup_sample:
    if (el==x):
        print("Num found")
# Print 1 to 100 using for  loop and range
for i in range (1, 101, 1):
    print(i)

# Print 100 to 1 using for loop and range

for inval in range (100, 0, -1):
    print(inval)
# Print multiplication table of n using for loop & range
op= int(input("Enter number"))

for i in range (1, 11):
    print(op*i)


