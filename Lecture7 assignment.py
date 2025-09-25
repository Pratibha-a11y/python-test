with open("Practice.txt", "r") as f:
    # f.write("Hi everyone\n this is learning session")
    # f.write("I am learning python")
    data= f.read()
new_data=data.replace("python", "lang")
print(new_data)

with open("Practice.txt", "w") as f:
    f.write(new_data)

def check_for_word():
    with open("Practice.txt", "r") as f:
        data= f.read()
        if (data.find("learning") != -1):
            print("found")
        else:
            print("Not found")
# WAP

def Check_for_line():
    word = "python"
    data = True
    line_no= 1
    with open("Practice.txt", "r") as f:
        while data:
            data= f.readline(word)
            if (word in data):
                print(line_no)
                return 
            line_no+=1
    return -1
print(Check_for_line())

        
#WAP

with open("Practice.txt", "r") as f:
    data= f.read()
    print(data)

    num = ""
    for i in range(len(data)):
        if(data[i]== ","):
            print(int(num))
            num= ""
        else
            num +=data[i]
