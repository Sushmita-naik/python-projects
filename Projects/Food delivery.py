import tkinter as tk
from tkinter import messagebox # to show popup messages
root=tk.Tk() #for window creations
root.title("Mini food delivery app")
root.geometry("600x800")
menu = {
    "Burger":150,
    "Pizza":9,
    "French fries":199,
    "Biriyani":148,
    "cola":50
}
cart=[] #empty list for the cart
def add_to_cart(item):
    cart.append(item)
    update_cart_display() #refreshes the cart UI

def update_cart_display():
    cart_listbox.delete(0,tk.END) # clears old cart display before updating
    total=0
    for item in cart:
        cart_listbox.insert(tk.END,item) #shows items in cart list on screen
        total=total+menu[item]
    total_label.config(text=f"Total: rs{total}") #updates total price

def place_order():
    if not cart:
        messagebox.showwarning("Cart is empty ", "Please add items to cart")
        return
    order_status_label.config(text="Order Placed")
    root.after(2000,lambda:order_status_label.config(text="Preparing food")) #these lines runs the function at a given milliseconds of times
    root.after(5000,lambda:order_status_label.config(text="Out of delivery"))
    root.after(5000,lambda:order_status_label.config(text="Delivered"))

tk.Label(root,text="Food Menu",font=("Arial",15)).pack(pady=10) #text labels used in gui apps
for item ,price in menu.items(): #gives foods and items
    tk.Button(root,text=f"{item}-rs{price}",command=lambda i=item: add_to_cart(i)).pack(pady=5) #pady gives spaces between the each titles

tk.Label(root,text="Your Cart",font=("Arial" ,15)).pack(pady=10) #for titles
cart_listbox=tk.Listbox(root,width=50,height=10)
cart_listbox.pack()
total_label=tk.Label(root,text="Total:rs 0",font=("Arial",12))
total_label.pack(pady=5)

tk.Button(root,text="Place Order",bg="green",fg="white",command=place_order).pack(pady=15)
order_status_label=tk.Label(root,text="",font=("Arial",12))
order_status_label.pack(pady=10)

root.mainloop()

# import tkinter as tk
# import json

# root=tk.Tk()
# root.title("Contact Book")
# root.geometry("400x400")
# contacts={}
# def add_contact():
#     name=name_entry.get()
#     phone=phone_entry.get()

#     if name=="" or phone=="":
#         return
#     contacts[name]=phone
#     update_listbox()
#     save_contacts()

#     name_entry.delete(0,tk.END)
#     phone_entry.delete(0,tk.END)

# def search_contact():
#     name=name_entry.get()

#     if name in contacts:
#         result_lable.config(text=f"Phone: {contacts[name]}")
#     else:
#         result_lable.config(text="Contact not found")

# def delete_contact():
#     name=name_entry.get()

#     if name in contacts:
#         del contacts[name]
#         update_listbox()
#         save_contacts()
#         result_lable.config(text="Contact deleted")
#     else:
#         result_lable.config("Contact not found")

# def update_listbox():
#     contact_listbox.delete(0,tk.END)
#     for name ,phone in contacts.items():
#         contact_listbox.insert(tk.END,f"{name}-{phone}")

# def save_contacts():
#     with open("Contacts.json", "w") as file:
#         json.dump(contacts,file)

# def load_contacts():
#     try:
#         with open("contacts.json","r") as file:
#             data=json.load(file)
#             for name,phone in data.items():
#                 contacts[name]=phone
#     except:
#         pass

# tk.Label(root,text="Name").pack(pady=3)
# name_entry=tk.Entry(root,width=40)
# name_entry.pack(pady=5)

# tk.Label(root,text="Phone number").pack(pady=3)
# phone_entry=tk.Entry(root,width=40)
# phone_entry.pack(pady=5)

# tk.Button(root,text="Add contacts",command=add_contact).pack(pady=3)
# tk.Button(root,text="Search contact",command=search_contact).pack(pady=3)
# tk.Button(root,text="Delete contact",command=delete_contact).pack(pady=3)

# contact_listbox=tk.Listbox(root,width=40,height=15)
# contact_listbox.pack(pady=5)

# result_lable=tk.Label(root,text="",fg="Yellow")
# result_lable.pack(pady=5)

# load_contacts()
# update_listbox()

# root.mainloop()


