# create a functionsfunction for avg of 3 nums
def avg(a,b,c):
    avg1= (a+b+c)/3
    print(avg1)
    
avg(1,2,3)

# WAF to print the length of a list 
def calc_len(list):
    print(len(list))
    return(len(list))

list= [4,56,67,87889,899,9]

calc_len(list)

 # WAF to print the elements of a list in a single line
 
def List_in_line(l1):
    s= ""
    for i in range(len(l1)):
      s= s+str(l1[i])
      i+=1
    print(s)

#l1 = ["abc","pqr"]
l1 = [34,45,6565]
List_in_line(l1)

# WAF to find factorial if n 
def calc_fact(n):
   # n = int(input("Enter any number"))
    fact=1
    for j in range(1, n+1):
        fact= j*fact
        j+=1
    print(fact)
    return(fact)

calc_fact(90)
   
# WAF to covert USD to INR
def calc_conv(p):
    conversion=p*88
    print(conversion)

calc_conv(11)

# WAF to input number and then print odd/even depending upon the input num

def num_type(a):
    if a%2==0:
        print("Even")
    else:
        print("Odd")

a = int(input("Enter any number"))
num_type(a)

# Recursion
def show(n):
    if(n==0):
        return
    print(n)
    show(n-1)

show(5)

# factorial in recusrion
def fact(n):
    if(n==1 or n==0):
        return 1
    return fact(n-1)* n

print(fact(5))

# write a recusrive function to calculate the sum of first n natual numbers
def calc_sum(n):
    if(n==1):
        return 1
    return calc_sum(n-1)+n

print(calc_sum(6))

# Write a recusrive function to print all elements in list
def print_list(List, idx=0):
    if (idx==len(List)):
        return
    print(List[idx])
    print_list(list, idx+1)

Fruits= ["Mango", "Apple"]

print_list(Fruits)