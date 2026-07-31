from tkinter import *
root = Tk()
root.geometry("200x200")

wel = Label(root, text = "Welcome")
wel.pack()

scroll_bar = Scrollbar(root)
scroll_bar.pack(side = "right", fill = Y)

myList = Listbox(root, yscrollcommand = scroll_bar.set)

for i in range(1,26):
    myList.insert(END, "Hi " + str(i))

myList.pack()
scroll_bar.config(command = myList.yview)

root.mainloop()