import tkinter as tk
import json

root=tk.Tk()
root.title("Contact Book")
root.geometry("400x400")
contacts={}
def add_contact():
    name=name_entry.get()
    phone=phone_entry.get()

    if name=="" or phone=="":
        return
    contacts[name]=phone
    update_listbox()
    save_contacts()

    name_entry.delete(0,tk.END)
    phone_entry.delete(0,tk.END)

def search_contact():
    name=name_entry.get()

    if name in contacts:
        result_lable.config(text=f"Phone: {contacts[name]}")
    else:
        result_lable.config(text="Contact not found")

def delete_contact():
    name=name_entry.get()

    if name in contacts:
        del contacts[name]
        update_listbox()
        save_contacts()
        result_lable.config(text="Contact deleted")
    else:
        result_lable.config("Contact not found")

def update_listbox():
    contact_listbox.delete(0,tk.END)
    for name ,phone in contacts.items():
        contact_listbox.insert(tk.END,f"{name}-{phone}")

def save_contacts():
    with open("Contacts.json", "w") as file:
        json.dump(contacts,file)

def load_contacts():
    try:
        with open("contacts.json","r") as file:
            data=json.load(file)
            for name,phone in data.items():
                contacts[name]=phone
    except:
        pass

tk.Label(root,text="Name").pack(pady=3)
name_entry=tk.Entry(root,width=40)
name_entry.pack(pady=5)

tk.Label(root,text="Phone number").pack(pady=3)
phone_entry=tk.Entry(root,width=40)
phone_entry.pack(pady=5)

tk.Button(root,text="Add contacts",command=add_contact).pack(pady=3)
tk.Button(root,text="Search contact",command=search_contact).pack(pady=3)
tk.Button(root,text="Delete contact",command=delete_contact).pack(pady=3)

contact_listbox=tk.Listbox(root,width=40,height=15)
contact_listbox.pack(pady=5)

result_lable=tk.Label(root,text="",fg="Yellow")
result_lable.pack(pady=5)

load_contacts()
update_listbox()

root.mainloop()

