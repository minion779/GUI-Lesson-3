from tkinter import *
root = Tk()
root.geometry("300x300")

lab = Label(root, text = "My Favourite Food Items")
lab.pack()

listbox  = Listbox(root, height = 10, width = 15, bg = "grey", activestyle = "dotbox", font = "Helvetica", fg = "yellow")
listbox.insert(1, "Nachos")
listbox.insert(2, "Pizza")
listbox.insert(3, "Burger")
listbox.insert(4, "Burrito")
listbox.insert(5, "Fries")
listbox.pack()





root.mainloop()