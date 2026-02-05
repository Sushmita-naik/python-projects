print("program is started")
import json #which helps to save dictionary data into a file and load it later
student={}
def add_student():
    name=input("enter the student name:")
    marks={}
    for subject in ["Maths","Science","English"]:
        score=int(input(f"Enter the student marks for {subject}:"))
        marks[subject]=score
    student[name]=marks
    print("student added successfully")

def calculate_average(marks):
        total=sum(marks.values())
        avg=total/len(marks)
        return avg
    
def find_topper():
        topper=None
        highest_avg=0
        for name ,marks in student.items():
            avg=calculate_average(marks)
            if avg>highest_avg:
                highest_avg=avg
                topper=name
        if topper:
            print("Topper is ",topper,"with average",highest_avg)
        else:
            print("No student found")
def search_student():
        name=input("Enter the name to search:")
        if name in student:
            marks=student[name]
            avg=calculate_average(marks)
            print("marks:",marks)
            print("average:",avg)
        else:
            print("Student not found")
    
def save_data():
        with open("student_data.json","w") as file:
            json.dump(student ,file)
        print("Data saved to file!\n")

def load_data():
        global student
        try:
            with open("student_data.json","r") as file:
                student = json.load(file)
            print("Data loaded successfully!\n")
        except FileNotFoundError:
            print("no previous data found\n")

load_data()
while True:
        print("1.Add student")
        print("2.topper student")
        print("3.Search student")
        print("4.Save data")
        print("5.Exit")

        choice=input("Enter your choice:")

        if choice=="1":
            add_student()
        elif choice=="2":
            find_topper()
        elif choice=="3":
            search_student()
        elif choice=="4":
            save_data()
        elif choice=="5":
            save_data()
            print("Exiting program.....")
            break
        else:
            print("Invalid choice")