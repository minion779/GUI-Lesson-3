from tkinter import *
root = Tk()
root.geometry("500x500")

root.title("Music Player")

topframe = Frame(root)
topframe.pack()

playing = Label(topframe, text = "Now Playing")
playing.pack()

listbox  = Listbox(topframe, height = 10, width = 20, bg = "grey", activestyle = "underline", font = "Arial", fg = "yellow")
listbox.insert(1, "Song A - The Intro")
listbox.insert(2, "Song B - Cool Beats")
listbox.insert(3, "Song C - Python Raps")
listbox.insert(4, "Song D - Coding Lofi")
listbox.insert(5, "Song E - Outro")
listbox.pack(pady = 10)

bottomframe = Frame(root)
bottomframe.pack()

b1_button = Button(bottomframe, text = "Play", fg = "black" , bg = "green")
b1_button.pack(side = LEFT, padx = 5)

b2_button = Button(bottomframe, text = "Pause", fg = "black" , bg = "orange")
b2_button.pack(side = LEFT, padx = 20)

b3_button = Button(bottomframe, text = "Next", fg = "black" , bg = "lightblue")
b3_button.pack(side = LEFT)



root.mainloop()