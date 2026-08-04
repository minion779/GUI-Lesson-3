from tkinter import *
root = Tk()
root.geometry("500x500")
root.title("Shopping Cart")

topframe = Frame(root)
topframe.pack()

items = Label(topframe, text = "Your Items", font = "Arial")
items.pack()

midframe = Frame(root)
midframe.pack()

scroll_bar = Scrollbar(midframe)
scroll_bar.pack(side = "right", fill = Y)

listbox = Listbox(midframe, height = 7, width = 20, bg = "white", activestyle= "underline", font = "Arial", fg = "black")

for i in range(1,21):
    listbox.insert(END, "Grocery Item " + str(i))
listbox.pack()
scroll_bar.config(command = listbox.yview)

bottomframe = Frame(root)
bottomframe.pack()

btn = Button(bottomframe, text = "Checkout", fg = "black", bg = "yellow", command = root.destroy)
btn.pack()

root.mainloop()

