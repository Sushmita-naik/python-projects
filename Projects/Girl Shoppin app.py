import tkinter as tk
from tkinter import messagebox
root=tk.Tk()
root.title("Girl Shopping app")
root.geometry("600x800")
menu={
    "Jeans":1000,
    "Top":500,
    "Kurta sets":800,
    "Ankle length":200,
    "Daily wears":400,
}
cart=[]
def add_to_cart(item):
	cart.append(item)
	update_cart_display()
	
def update_cart_display():
     cart_listbox.delete(0, tk.END)
     total_price = 0
     for item in cart:
        cart_listbox.insert(tk.END, item)
        total_price = total_price + menu[item]
     total_label.config(text=f"Total Price: Rs {total_price}")
	

def Check_out():
     if not cart:
	     messagebox.showwarning("Cart is empty","Please add some items to the cart")
          return
     order_status_label.config(text="Order confirmed")
     root.after(1000,lambda:order_status_label.config(text="Order is packed"))
     root.after(1500,lambda:order_status_label.config(text="Order is shipped"))
     root.after(3000,lambda:order_status_label.config(text="Order is delivered"))
tk.Label(root,text="Dress Menu",font=("Arial",20)).pack(pady=10)
for item,price in menu.items():
     tk.Button(root,text=f"{item} rs{price}",command=lambda i=item: add_to_cart(i)).pack(pady=10)
tk.Label(root,text="Your cart",font=("Arial",15)).pack(pady=10)
cart_listbox=tk.Listbox(root,width=50,height=10)
cart_listbox.pack()
total_label=tk.Label(root,text="Total:rs 0",font=("Arial",15))
total_label.pack(pady=10)

tk.Button(root,text="Check Out",bg="Green",fg="White",command=Check_out).pack(pady=10)
order_status_label=tk.Label(root,text="",font=("Arial",15))
order_status_label.pack(pady=10)
