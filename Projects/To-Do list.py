from tkinter import*
import json

root=Tk() #creates the app window
root.title("My To-Do List") #name shown at the top
root.geometry("700x800")

def add_task():
    task=task_entry.get()
    if task != "":
        listbox.insert(END,task)
        task_entry.delete(0,END)

def delete_task():
    try:
        selected=listbox.curselection()[0]
        listbox.delete(selected)
    except IndexError:
        pass

def save_task():
    tasks=listbox.get(0,END)
    with open("tasks.json","w") as file:
        json.dump(tasks, file)

def load_task():
    try:
        with open("tasks.json","r") as file:
            tasks=json.load(file)
            for task in tasks:
                listbox.insert(END,task)
    except FileNotFoundError:
        pass

task_entry=Entry(root,width=25,font=("Arial",15))
task_entry.pack(pady=10)

Button(root,text="Add task",command=add_task).pack(pady=5)
Button(root,text="Delete Task",command=delete_task).pack(pady=5)
Button(root,text="Save Tasks",command=save_task).pack(pady=5)

listbox=Listbox(root,width=35,height=15,font=("Arial",15))
listbox.pack(pady=10)
load_task()
root.mainloop()



