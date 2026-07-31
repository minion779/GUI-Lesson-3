from tkinter import *
root = Tk()
root.geometry("300x200")

statement1 = Label(root, text = "Chocos and Ice Creams", font = "40")
statement1.pack(pady = 20)

topframe = Frame(root)
topframe.pack()

b1_button = Button(topframe, text = " White Choco", fg = "red" , bg = "beige")
b1_button.pack(side = LEFT, padx = 5)

b2_button = Button(topframe, text = "Milk Choco", fg = "red" , bg = "brown")
b2_button.pack(side = LEFT, padx = 5)

b3_button = Button(topframe, text = "Dark Choco", fg = "red" , bg = "black")
b3_button.pack(side = LEFT, padx = 5)

bottomframe = Frame(root)
bottomframe.pack(side = "bottom")

b4_button = Button(bottomframe, text = "Vanilla", fg = "green", bg = "yellow")
b4_button.pack(side = "bottom", pady = 5)

b5_button = Button(bottomframe, text = "Chocolate", fg = "green", bg = "brown")
b5_button.pack(side = "bottom", pady = 5)

b6_button = Button(bottomframe, text = "Strawberry", fg = "green", bg = "pink")
b6_button.pack(side = "bottom", pady = 5)


root.mainloop()