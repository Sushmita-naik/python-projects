print("Uploaded to GitHub")
print("Sushmita")
print(10 + 20)
print("Python practice")


while True:
    n = int(input("Enter number (0 to stop): "))
    if n == 0:
        break
    print("You entered", n)
fruits = ["apple", "banana", "mango"]
print(fruits[0])   # apple
fruits.append("orange")
print(fruits)

def greet(name):
    print("Hello world")
greet("Sushmita")
greet("Python learner")

name=input("Enter your name")
print(name)
print("Hello",name)

number=int(input("Enter the number"))
print(number)
if number%2==0:
    print("even")
else:
    print("Odd")

num1=int(input("Enter the num1"))
num2=int(input("enter the num2"))
if num1>num2:
    print("num1 is greater", num1)
else:
    print("Num2 is greter", num2)


for i in range(3):
    for j in range(3):
        print("*", end=" ")
    print()
a=0
b=1
sequence=int(input("Enter the number of sequenses:"))
for i in range(sequence):
    c=a+b
    print(c)
    a=b
    b=c

sequence=int(input("Enter the number of sequences:"))
num=(input("Enter the numbers:"))
for i in range(sequence):
        
 if num == num[::-1]:
        print("Palindrome")
 else:
        print("Not palindrome")

num = input("Enter a word: ")
if num == num[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")

num=int(input("Enter the number:"))
if num<=1:
    print("Not prime")
else:
    for i in range(2,num):
        if num%i==0:
            print("Not prime")
            break
    else:
         print("Prime")

name=input("Enter the name:")
print(name)
print(name[::-1])

num=int(input("Enter the number:"))
rev =0

while(num>0):
    digit=num%10
    rev=rev*10+digit
    num=num//10
print(rev)

sum=0
n=int(input("Enter how many number"))
for i in range(n):
    num=int(input("Enter a number:"))
    sum=sum+num
print(sum)

sum = 0
n = int(input("Enter how many numbers: "))

for i in range(n):
    num = int(input("Enter a number: "))
    sum = sum + num

print("Sum =", sum)

count=0
word=input("Enter the word:")
for ch in word:
    if ch in "aeiou":
        count=count+1
print(count)

n1=int(input("Enter the n1"))
print(n1)
n2=int(input("Enter n2:"))
print(n2)
for i in range(n1,n2,2):
    print(i)
print("These are even numbres")
for i in range(n1,n2+1):
    if i%2 !=0:
        print(i)
print("these are odd numbers:")

year=int(input("Enter a year:"))
if year%4==0 and year%100!=0 or year%400==0:
    print("Leap year")
else:
    print("Not a leap year")

fact=1
n=int(input("Enter the number:"))
print(n)
for i in range(1,n+1):
    fact=fact*i
print(fact)

import random

secret = random.randint(1, 20)

while True:
    guess = int(input("Guess a number between 1 and 20: "))

    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct! You guessed it 🎉")
        break

for i in range(1,5):
    for j in range(i):
        print("*",end=" ")
    print()


# lists tuples and dictionary
marks=[14,45,67.7,99.9]
print(marks)
print(type(marks))
print(marks[2])
print(len(marks))

# list slicing 
marks=[99, 90, 0.99, 78.8]
print(marks)
print(marks[1:4])
print(marks[-4:-1])

# list methods
student=["Sushmita","Sharanya","Sammu","Nishmi","Ranju"]
print(student)
student.append("sharadvi")
print(student)

marks=[99.9, 89,9, 78.8, 67,8]
print(marks)
marks.reverse()
print(marks)
marks.insert(3,100)
print(marks)
print(marks.sort())
print(marks.sort(reverse=True))

nums=[10,20,30,40,50]
print(nums[0])
print(nums[1])
print(nums[2])
print(nums[-1])
print(nums[-2])
print(nums[1:])
print(nums[0:7])
print(nums[2:5])
print(nums[0:7:2])
print(nums[1:7:2])
print(nums[0:7:2])
print(nums[::-1])
print(nums[-1:-5])

letters=['a', 'b', 'c', 'd', 'e', 'f', 'g']
print(letters[-4:])
print(letters[0:5])
print(letters[-5:][::-1])
print(letters[-6:-2])

data=[5,10,15,20,25,30,35,40]
data.pop(7)
data.pop(6)
print(data)
print(data[0:4])
print(data[4:])
print(data[0:4]+data[4:])
print(data[::-1])

text="PYTHONPROGRAM"
print(text[0:6])
print(text[-7:])
print(text[0:14:2])
print(text[::-1])
print(text[6:])

# hiding numbers
phoneno=input("Enter your phone no:")
markes=phoneno[:2]+"*" * (len(phoneno)-4) +phoneno[-2:]
print("The phone no is", markes)

emailid=input("Enter your mail ID:")
print(emailid)
username=emailid[0:12]
print(username)
Domain=emailid[12:]
print(Domain)

name=input("Enter your input:")
print(name)
reverse=name[::-1]
print(reverse)

word=input("Enter the word:")
correct=word[0:]
print(correct)
reverse=word[::-1]
print(reverse)
if correct==reverse:
    print("Palindrome")
else:
    print("Not a palindrome")

creditcard=input("Enter the credit card no:")
last4=creditcard[-4:]
hidden_length=len(creditcard)-4
stars="*" * hidden_length
hide=stars+last4
print("hided card number is:", hide)


# tuple in python
tuple=(1,2,3,4,56)
print(type(tuple))
print(tuple[0])
print(tuple[1])
tup=()
print(tup)
tup=(1)
print(type(tup))
# slicing
tup=(12,34,56,78)
print(tup[2:4])
print(tup.index(56))
print(tup.count(12))

list=[]
for i in range(3):
   movies=input("Enter 3 favorite movies")
   print(movies)
   list.append(movies)
   print(list)

list1=[1,2,3,2,1]
list2=[5,6,7,8,9]
copy_list1=list.copy()
copy_list1.reverse()

if list==copy_list1:
    print("palindrome")
else:
    print("Not a palindrome")


tuple=("C","D","A","A","B","B","A")
print(tuple.count("A"))

list=["C","D","A","A","B","B","A"]
list.sort()
print(list)

numbers=(4,8,1,9,2)
print(len(numbers))
print(max(numbers))
print(min(numbers))

student=("Sushmita",17,"Airtificial Imtelligence")
print("Name",student[0],", Age",student[1],", Branch",student[2])

a=5
b=10
a,b=b,a
print(a)
print(b)

marks=[23,45,67,89,90]
marks_tuple=tuple(marks)
print(marks_tuple)
print(type(marks_tuple))

marks=(23,45,67,89,90)
marks_list=list(marks)
print(marks_list)
print(type(marks_list))

data=(10,20,30,40,50)
data_list=list(data)
print(data_list)
print(type(data_list))
index_of_30=data_list.index(30)
data_list[index_of_30]=300
print(data_list)
data=tuple(data_list)
print(data)

student = ("Sushmita", 17, "A", 89.5)
print(student[0],"is",student[1],"years old and scored",student[3])

temps = (32, 35, 31, 30, 33, 36, 34)
avg_temp=sum(temps)/len(temps)
print(avg_temp)
print(max(temps))
for t in temps:
    if t>33:
        print(t)

products = (
    ("Pen", 10),
    ("Notebook", 50),
    ("Bag", 500),
    ("Bottle", 120)
)
print("Products name")
for product in products:
    print(product[0])
print("Products costing more than 100:")
for product in products:
    if product[1]>100:
        print(product[0]," ",product[1])
total_cost=0
for product in products:
    total_cost=total_cost+product[1]
print("The total cost is:", total_cost)

# dictionary
information= {
    "key" : "value",
    "name":"Sushmita",
    "Subjects":["ADA","DBMS","AI"],
    "friends":("Sammu","Nishmi","Sharanya","Ranju","Sharadvi"),
    "college" : "Alvas",
    "Age" : 19,
    "year":2006, 

}
print(information)
print(information["Age"])
print(information["college"])
print(information["friends"])
print(information["name"])
print(information["Subjects"])
print(information["year"])
information["name"]="Tanu" # overwrite
information["surname"]="naik"
print(information)

null_dict={}
null_dict["name"]="Sushmita"
print(null_dict)

dictionary={
    "name":"Sushmita",
    "age": "19",
    "course":"AIML",
}
print(dictionary)

car = {
    "brand": "Toyota",
    "model": "Innova",
    "year": 2020
}
print(car["brand"])
car["year"]=2022
print(car)
car["color"]="white"
print(car)

info= {
    "name":"Sussu",
    "Marks":{
        "Phy":99.9,
        "Chem":100,
        "Maths":200,
    }
}
print(info)
print(info["name"])
print(info["Marks"])
print(info["Marks"]["Chem"]) #use square braces 
print(info.keys)
print(list(info.keys()))
#methods
print(info.values())
print(list(info.values()))
print(info.get("Marks"))
print(info.get("name"))
print(info.get("name1")) #it will give none it simillar to same methods which we used previously but b using this method it will give none as the output
new_dict= { "name":"Sushmita"}
info.update(new_dict)
print(info)

sub={
    "Phy":99,
    "chem":100,
    "Maths":99.99
}
print(sub)
total_marks=sub["chem"]+sub["Maths"]+sub["Phy"]
average_marks=total_marks/3
print(total_marks)
print(average_marks)

person = {
    "name": "Rahul",
    "age": 18,
    "city": "Mangalore"
}
if "age" in person:
    print("Exists")
else:
    print("Not ")


data = {"a": 10, "b": 20, "c": 30, "d": 40}
count=len(data)
print("The total keys are",count)

marks = {
    "Sushmita": 85,
    "Rahul": 72,
    "Ananya": 91,
    "Vikram": 67
}
print(max(marks))
for name,score in marks.items():
    if score>80:
        print(name)

squares={}
for num in range(1,3):
    squares[num]=num*num
    print(squares)

prices = {
    "pen": 10,
    "notebook": 50,
    "bag": 500,
    "bottle": 120
}
new_dict=prices.keys()
print(new_dict)
for item,price in prices.items():
    if price > 100:
        print(item,"->",price)
total_cost=sum(prices.values())
print("Total cost=",total_cost)

student = {"name": "Sushmita", "age": 19, "course": "BCA"}
keys=input("Enter the keys:")

if keys in student:
        print("Found")
else:
        print("Not found")

dictionary= {
    "sammu":"9482648087",
    "Ranju":"7349207527",
    "Sussu":"7756051487",
}
name=input("Enter the name:")
if name in dictionary:
    print("phoen no is",dictionary[name])
else:
    print("not found")

marks = {
    "Sushmita": 85,
    "Rahul": 72,
    "Ananya": 91,
    "Vikram": 67
}
print(marks.keys())
for student in marks:
    print(student)
for name,score in marks.items():
    if score > 80:
        print("The studetn who scored more",name)
top_student=" "
highest_score=0
for student,score in marks.items():
    if score > highest_score:
        highest_score=score
        top_student=student
print("Top score is",top_student,"with",highest_score,"marks")

x=input("Enter the sentence:")
print(x)
words=x.split()
word_count={}
for word in words:
    if word in word_count:
        word_count[word]=word_count[word]+1
    else:
        word_count[word]=1
print("Word count")
print(word_count)

cart= {
    "Dress":1000,
    "phone":50000,
    "television":1000000,
    "Refrigerator":50
    
}
print("Items in cart:")
for item,price in cart.items():
    print(item,"->",price)
print("Item costing more that 100:")
for item,price in cart.items():
    if price > 100:
        print(item,"->",price)
total_count=0
for price in cart.values():
    total_count=total_count+price
print("Total values are:", total_count)
   
fees = {
    "Sushmita": 25000,
    "Rahul": 18000,
    "Ananya": 30000,
    "Vikram": 15000,
    "Meera": 22000
}
print("The students and their fees are:")
for name,amount in fees.items():
    print(name,"->",amount)
for name,amount in fees.items():
    if amount > 20000:
        print(name, "->",amount)
total_fees=0
for amount in fees.values():
    total_fees=total_fees+amount
print(total_fees, "this much")

# sets
set={1,2,3,4,"Sussu",1.99}
print(set)
print(type(set))
print(len(set))

subejcts= {
    "Python","java","c++","python","java","python","java","c++","c"
}
print(subejcts)
print(len(subejcts))

set={10,20,30,40,50}
print(set)

numbers = {10, 20, 30}
numbers.add(60)
print(numbers)

nums = {10, 20, 30, 40}
nums.remove(20)
print(nums)

marks = [85, 90, 85, 92, 90, 88]
my_set=set(marks)
print(my_set)
#  dictionary
information= {
    "key" : "value",
    "name":"Sushmita",
    "Subjects":["ADA","DBMS","AI"],
    "friends":("Sammu","Nishmi","Sharanya","Ranju","Sharadvi"),
    "college" : "Alvas",
    "Age" : 19,
    "year":2006, 

}
print(information)
print(information["Age"])
print(information["college"])
print(information["friends"])
print(information["name"])
print(information["Subjects"])
print(information["year"])
information["name"]="Tanu" # overwrite
information["surname"]="naik"
print(information)

null_dict={}
null_dict["name"]="Sushmita"
print(null_dict)

dictionary={
    "name":"Sushmita",
    "age": "19",
    "course":"AIML",
}
print(dictionary)

car = {
    "brand": "Toyota",
    "model": "Innova",
    "year": 2020
}
print(car["brand"])
car["year"]=2022
print(car)
car["color"]="white"
print(car)

info= {
    "name":"Sussu",
    "Marks":{
        "Phy":99.9,
        "Chem":100,
        "Maths":200,
    }
}
print(info)
print(info["name"])
print(info["Marks"])
print(info["Marks"]["Chem"]) #use square braces 
print(info.keys)
print(list(info.keys()))
#methods
print(info.values())
print(list(info.values()))
print(info.get("Marks"))
print(info.get("name"))
print(info.get("name1")) #it will give none it simillar to same methods which we used previously but b using this method it will give none as the output
new_dict= { "name":"Sushmita"}
info.update(new_dict)
print(info)

sub={
    "Phy":99,
    "chem":100,
    "Maths":99.99
}
print(sub)
total_marks=sub["chem"]+sub["Maths"]+sub["Phy"]
average_marks=total_marks/3
print(total_marks)
print(average_marks)

person = {
    "name": "Rahul",
    "age": 18,
    "city": "Mangalore"
}
if "age" in person:
    print("Exists")
else:
    print("Not ")


data = {"a": 10, "b": 20, "c": 30, "d": 40}
count=len(data)
print("The total keys are",count)

marks = {
    "Sushmita": 85,
    "Rahul": 72,
    "Ananya": 91,
    "Vikram": 67
}
print(max(marks))
for name,score in marks.items():
    if score>80:
        print(name)

squares={}
for num in range(1,3):
    squares[num]=num*num
    print(squares)

prices = {
    "pen": 10,
    "notebook": 50,
    "bag": 500,
    "bottle": 120
}
new_dict=prices.keys()
print(new_dict)
for item,price in prices.items():
    if price > 100:
        print(item,"->",price)
total_cost=sum(prices.values())
print("Total cost=",total_cost)

student = {"name": "Sushmita", "age": 19, "course": "BCA"}
keys=input("Enter the keys:")

if keys in student:
        print("Found")
else:
        print("Not found")

dictionary= {
    "sammu":"9482648087",
    "Ranju":"7349207527",
    "Sussu":"7756051487",
}
name=input("Enter the name:")
if name in dictionary:
    print("phoen no is",dictionary[name])
else:
    print("not found")

marks = {
    "Sushmita": 85,
    "Rahul": 72,
    "Ananya": 91,
    "Vikram": 67
}
print(marks.keys())
for student in marks:
    print(student)
for name,score in marks.items():
    if score > 80:
        print("The studetn who scored more",name)
top_student=" "
highest_score=0
for student,score in marks.items():
    if score > highest_score:
        highest_score=score
        top_student=student
print("Top score is",top_student,"with",highest_score,"marks")

x=input("Enter the sentence:")
print(x)
words=x.split()
word_count={}
for word in words:
    if word in word_count:
        word_count[word]=word_count[word]+1
    else:
        word_count[word]=1
print("Word count")
print(word_count)

cart= {
    "Dress":1000,
    "phone":50000,
    "television":1000000,
    "Refrigerator":50
    
}
print("Items in cart:")
for item,price in cart.items():
    print(item,"->",price)
print("Item costing more that 100:")
for item,price in cart.items():
    if price > 100:
        print(item,"->",price)
total_count=0
for price in cart.values():
    total_count=total_count+price
print("Total values are:", total_count)
   
fees = {
    "Sushmita": 25000,
    "Rahul": 18000,
    "Ananya": 30000,
    "Vikram": 15000,
    "Meera": 22000
}
print("The students and their fees are:")
for name,amount in fees.items():
    print(name,"->",amount)
for name,amount in fees.items():
    if amount > 20000:
        print(name, "->",amount)
total_fees=0
for amount in fees.values():
    total_fees=total_fees+amount
print(total_fees, "this much")

users = {
    "Sushmita":"668284",
    "tanu":"sususu",
    "sammu":"ererere"
}
   
username=input("Enter the username:")
password=input("Enter the password:")
if username in users:
    if users[username]==password:
        print("Login successful")
    else:
        print("Wrong pass word")
else:
    print("wrong useranme and password")

dictionary= {
    "table":["a piece of furniture","list of facts"],
    "cat":"a small animal"

}
print(dictionary)
dict={}
marks1=input("Enter the marks of phy:")
dict.update({"phy":marks1})
marks2=input("Enter the marks of eng:")
dict.update({"chem":marks2})
marks3=input("enter the marks bio:")
dict.update({"bio":marks3})
print(dict)

from flask import Flask, jsonify

app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "Welcome to my Python Backend!"

# Route to get student data
@app.route("/student")
def student():
    data = {
        "name": "Sushmita",
        "age": 19,
        "course": "BCA"
    }
    return jsonify(data)

# Run the server
if __name__ == "__main__":
    app.run(debug=True)

# sets
set={1,2,3,4,"Sussu",1.99}
print(set)
print(type(set))
print(len(set))

subejcts= {
    "Python","java","c++","python","java","python","java","c++","c"
}
print(subejcts)
print(len(subejcts))

set={10,20,30,40,50}
print(set)

numbers = {10, 20, 30}
numbers.add(60)
print(numbers)

nums = {10, 20, 30, 40}
nums.remove(20)
print(nums)

marks = [85, 90, 85, 92, 90, 88]
my_set=set(marks)
print(my_set)

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(A.union(B))
print(A.intersection(B))

sushmita_sports = {"cricket", "badminton", "chess"}
rahul_sports = {"football", "cricket", "chess"}
print("The sports which are both likes:",sushmita_sports.union(rahul_sports))
print("The sports which liked by them:",sushmita_sports.intersection(rahul_sports))
print("The sports which are liked by sushmita",sushmita_sports)

fruits=set()
for i in range(5):
    fruit=input("enter the fruits:")
    fruits.add(fruit)
print("your fav fruits are:")
print(fruits)    

set={"red","blue","green","yellow"}
set.add("black")
print(set)

numbers = [10, 20, 10, 30, 40, 20, 50]
my_set=set(numbers)
print(my_set)
print(type(my_set))
print(type(numbers))

# loops
for i in range(1,11):
    print(i)
for i in range(1,20):
    if i%2==0:
        print(i)

for i in range(1,11):
    print("5 x",i,"=",5*i)

letter=input("Enter a letter:")
print(letter)
for letters in letter:
    print(letters)

numbers = [10, 20, 30, 40, 50]
total=0
for num in numbers:
    total=total+num
print("The sum is:",total)

import tkinter as tk
from tkinter import PhotoImage

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x450")

# Load calculator image
img = PhotoImage(file="calculator.png")
img_label = tk.Label(root, image=img)
img_label.pack(pady=5)

# Entry box to show numbers
entry = tk.Entry(root, width=20, font=("Arial", 18), borderwidth=5, relief="ridge")
entry.pack(pady=10)

# Function to click buttons
def click(num):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, str(current) + str(num))

# Function to clear screen
def clear():
    entry.delete(0, tk.END)

# Function to calculate result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Buttons layout
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('C',4,1), ('=',4,2), ('+',4,3),
]

for (text, row, col) in buttons:
    if text == "C":
        action = clear
    elif text == "=":
        action = calculate
    else:
        action = lambda x=text: click(x)

    tk.Button(root, text=text, width=5, height=2, font=("Arial", 14),
              command=action).grid(row=row, column=col, padx=5, pady=5)

root.mainloop()

i=1
while(i<=100):
    print(i)
    i=i+1

i=100
while(i>=1):
    print(i)
    i=i-1

num=int(input("Enter the number:"))
i=1
while(i<=10):
    print("num x",i,"=",num*i)
    i=i+1

list=[1,4,9,16,25,36,49,64,81,100]
idx=0
while(idx<len(list)):
    print(list[idx])
    idx=idx+1

tuple=(1,4,9,16,25,36,49,64,81,100)
key=int(input("enter the key:"))
i=0
while i<len(tuple):
    if(tuple[i]==key):
        print("number found at the index",i)
        break
    i=i+1
else:
    print("not found")

num=int(input("Enter the number:"))
while(num<6):
    print(num)
    num=num+1
num=int(input("Enter the number:"))
i=1
add=0
while(i<=num):
    add=add+i
    i=i+1
print(add)

num=int(input("Enter the number:"))
i=1
while(i<=10):
    print("num x",i,"=",num*i)
    i=i+1

num=int(input("Enter the number:"))
i=1
while(i<=10):
    print(num,"x",i,"=",num*i)
    i=i+1

password="python123"
user_password=input("enter the passwrod:")
while user_password != password:
    print("wrong password try again")
    user_password=input("enter password:")
print("access granted")

num=int(input("enter the number:"))
count=0

while(num!=0):
    num=num//10
    count=count+1
print(count)

num=int(input("enter the number:"))
reverse=0
while num!=0:
    last_digit=num%10
    reverse=reverse*10+last_digit
    num-num//10
print("the reversed number is:",reverse)

# dictionary
information= {
    "key" : "value",
    "name":"Sushmita",
    "Subjects":["ADA","DBMS","AI"],
    "friends":("Sammu","Nishmi","Sharanya","Ranju","Sharadvi"),
    "college" : "Alvas",
    "Age" : 19,
    "year":2006, 

}
print(information)
print(information["Age"])
print(information["college"])
print(information["friends"])
print(information["name"])
print(information["Subjects"])
print(information["year"])
information["name"]="Tanu" # overwrite
information["surname"]="naik"
print(information)

null_dict={}
null_dict["name"]="Sushmita"
print(null_dict)

dictionary={
    "name":"Sushmita",
    "age": "19",
    "course":"AIML",
}
print(dictionary)

car = {
    "brand": "Toyota",
    "model": "Innova",
    "year": 2020
}
print(car["brand"])
car["year"]=2022
print(car)
car["color"]="white"
print(car)

info= {
    "name":"Sussu",
    "Marks":{
        "Phy":99.9,
        "Chem":100,
        "Maths":200,
    }
}
print(info)
print(info["name"])
print(info["Marks"])
print(info["Marks"]["Chem"]) #use square braces 
print(info.keys)
print(list(info.keys()))
#methods
print(info.values())
print(list(info.values()))
print(info.get("Marks"))
print(info.get("name"))
print(info.get("name1")) #it will give none it simillar to same methods which we used previously but b using this method it will give none as the output
new_dict= { "name":"Sushmita"}
info.update(new_dict)
print(info)

sub={
    "Phy":99,
    "chem":100,
    "Maths":99.99
}
print(sub)
total_marks=sub["chem"]+sub["Maths"]+sub["Phy"]
average_marks=total_marks/3
print(total_marks)
print(average_marks)

person = {
    "name": "Rahul",
    "age": 18,
    "city": "Mangalore"
}
if "age" in person:
    print("Exists")
else:
    print("Not ")


data = {"a": 10, "b": 20, "c": 30, "d": 40}
count=len(data)
print("The total keys are",count)

marks = {
    "Sushmita": 85,
    "Rahul": 72,
    "Ananya": 91,
    "Vikram": 67
}
print(max(marks))
for name,score in marks.items():
    if score>80:
        print(name)

squares={}
for num in range(1,3):
    squares[num]=num*num
    print(squares)

prices = {
    "pen": 10,
    "notebook": 50,
    "bag": 500,
    "bottle": 120
}
new_dict=prices.keys()
print(new_dict)
for item,price in prices.items():
    if price > 100:
        print(item,"->",price)
total_cost=sum(prices.values())
print("Total cost=",total_cost)

student = {"name": "Sushmita", "age": 19, "course": "BCA"}
keys=input("Enter the keys:")

if keys in student:
        print("Found")
else:
        print("Not found")

dictionary= {
    "sammu":"9482648087",
    "Ranju":"7349207527",
    "Sussu":"7756051487",
}
name=input("Enter the name:")
if name in dictionary:
    print("phoen no is",dictionary[name])
else:
    print("not found")

marks = {
    "Sushmita": 85,
    "Rahul": 72,
    "Ananya": 91,
    "Vikram": 67
}
print(marks.keys())
for student in marks:
    print(student)
for name,score in marks.items():
    if score > 80:
        print("The studetn who scored more",name)
top_student=" "
highest_score=0
for student,score in marks.items():
    if score > highest_score:
        highest_score=score
        top_student=student
print("Top score is",top_student,"with",highest_score,"marks")

x=input("Enter the sentence:")
print(x)
words=x.split()
word_count={}
for word in words:
    if word in word_count:
        word_count[word]=word_count[word]+1
    else:
        word_count[word]=1
print("Word count")
print(word_count)

cart= {
    "Dress":1000,
    "phone":50000,
    "television":1000000,
    "Refrigerator":50
    
}
print("Items in cart:")
for item,price in cart.items():
    print(item,"->",price)
print("Item costing more that 100:")
for item,price in cart.items():
    if price > 100:
        print(item,"->",price)
total_count=0
for price in cart.values():
    total_count=total_count+price
print("Total values are:", total_count)
   
fees = {
    "Sushmita": 25000,
    "Rahul": 18000,
    "Ananya": 30000,
    "Vikram": 15000,
    "Meera": 22000
}
print("The students and their fees are:")
for name,amount in fees.items():
    print(name,"->",amount)
for name,amount in fees.items():
    if amount > 20000:
        print(name, "->",amount)
total_fees=0
for amount in fees.values():
    total_fees=total_fees+amount
print(total_fees, "this much")

users = {
    "Sushmita":"668284",
    "tanu":"sususu",
    "sammu":"ererere"
}
   
username=input("Enter the username:")
password=input("Enter the password:")
if username in users:
    if users[username]==password:
        print("Login successful")
    else:
        print("Wrong pass word")
else:
    print("wrong useranme and password")

dictionary= {
    "table":["a piece of furniture","list of facts"],
    "cat":"a small animal"

}
print(dictionary)
dict={}
marks1=input("Enter the marks of phy:")
dict.update({"phy":marks1})
marks2=input("Enter the marks of eng:")
dict.update({"chem":marks2})
marks3=input("enter the marks bio:")
dict.update({"bio":marks3})
print(dict)

# functions
def name():
    print("name is sushmita")
name()

def addnumbers(x,y):
    result=x+y
    print("The result is:",result)
addnumbers(5,6)

def add(a,b):
    return a+b
result=add(5,3)
print(result)

def greet():
    print("Hello my name is sushmita!")
greet()

def addnumbers(a,b):
    result=a+b
    print("result",result)
addnumbers(12,24)

def check_even_odd(num):
    result=num%2
    if num%2==0:
        print("even")
    else:
        print("odd")
check_even_odd(4)

def find_largest(a,b):
    if a>b:
        print("a is greatot",a)
    else:
        print("b is greator")
find_largest(19,20)

def add_n(n):
    total=0
    for i in range(1,n+1):
        total=total+i
        return total
add_n(5)
print("sum=")

def table(num):
    for i in range(num):

def hello():
    print("good morning:")
hello()

def squre(num):
    result=num*num
    print(result)
squre(9)

def is_even(num):
    result=num%2
    if num%2==0:
        print("even")
    else:
        print("odd")
is_even(8)

def largest(a,b,c):
    if a>b and a>c:
        print("a is greator",a)
    elif b>a and b>c:
        print("b is greator",b)
    else:
        print("c is greator",c)
largest(2,3,4)

def factorial(n):
    if n<0:
        return n
    result=1
    for i in range(1,n+1):
        result=result*i
    return result
num=int(input("enter the number:"))
print(factorial(num))

def count_letters(word):
    count=0
    for letter in word:
        count=count+1
    return count
words=input("enter the word:")
print(count_letters(words))

def login(username,password):
    correct_username="sushmitanaik"
    correct_password="123445"
    if username==correct_username and password==correct_password:
        return True
    else:
        return False
u=input("enter the username:")
p=input("enter the password")
if login(u,p):
    print("login successfull")
else:
    print("unsuccessfull")

def calculate_bill(price,quantity):
    total=price*quantity
    return total
p=float(input("enter the price"))
q=int(input("enter the quantity:"))
print("total bill is:",calculate_bill(p,q))

def convert_to_celsius(fahrenheit):
    celsius=(fahrenheit-32)* 5/9
    return celsius
f=float(input("enter the fahreneit"))
print("temparature in celcius is:",convert_to_celsius(f))

def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mult(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "cannot devide by 0:"
    return a/b
def modulus(a,b):
    return a%b

print("1.add")
print("2.sub")
print("3.multiplt")
print("4.division")
print("5.reminder")

choice=input("enter your choice (1-5):")
num1=float(input("Enter your number1:"))
num2=float(input("enter your num2:"))

if choice == "1":
    print("result=",add(num1,num2))
elif choice == "2":
    print("result=",sub(num1,num2))
elif choice == "3":
    print("result=",mult(num1,num2))
elif choice== "4":
    print("result=",div(num1,num2))
elif choice == "5":
    print("result=",div(num1,num2))
else:
    print("invalid choice")