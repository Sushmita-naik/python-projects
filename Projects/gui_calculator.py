from tkinter import * # imports everything from the tkinter library gives access to the buttons,entry label grid used in desktop apps,forms,calculators login windows ,small games,tools

root = Tk() # create main applications window
root.title("Calculator") # set the name shown at the top of the window

display = Entry(root, width=50, font=("italian", 25), borderwidth=20, relief=RIDGE, justify="right") #creates a text box where no and results appear
display.grid(row=0, column=0, columnspan=4, pady=10) #used in  forms ,login screens ,search bars ,chat input boxes

def press(num):
    current = display.get()
    display.delete(0, END)
    display.insert(0, current + str(num))


def clear():
    display.delete(0, END)

def equal():
    try:
        result = eval(display.get())
        display.delete(0, END)
        display.insert(0, result)
    except:
        display.delete(0, END)
        display.insert(0, "Error")


Button(root, text="7", width=5, height=2, command=lambda: press(7)).grid(row=1, column=0)
Button(root, text="8", width=5, height=2, command=lambda: press(8)).grid(row=1, column=1)
Button(root, text="9", width=5, height=2, command=lambda: press(9)).grid(row=1, column=2)
Button(root, text="/", width=5, height=2, command=lambda: press("/")).grid(row=1, column=3)

Button(root, text="4", width=5, height=2, command=lambda: press(4)).grid(row=2, column=0)
Button(root, text="5", width=5, height=2, command=lambda: press(5)).grid(row=2, column=1)
Button(root, text="6", width=5, height=2, command=lambda: press(6)).grid(row=2, column=2)
Button(root, text="*", width=5, height=2, command=lambda: press("*")).grid(row=2, column=3)

Button(root, text="1", width=5, height=2, command=lambda: press(1)).grid(row=3, column=0)
Button(root, text="2", width=5, height=2, command=lambda: press(2)).grid(row=3, column=1)
Button(root, text="3", width=5, height=2, command=lambda: press(3)).grid(row=3, column=2)
Button(root, text="-", width=5, height=2, command=lambda: press("-")).grid(row=3, column=3)

Button(root, text="C", width=5, height=2, command=clear).grid(row=4, column=0)
Button(root, text="0", width=5, height=2, command=lambda: press(0)).grid(row=4, column=1)
Button(root, text="=", width=5, height=2, command=equal).grid(row=4, column=2)
Button(root, text="+", width=5, height=2, command=lambda: press("+")).grid(row=4, column=3)

root.mainloop()










