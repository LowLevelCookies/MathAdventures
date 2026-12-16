import tkinter as tk
from tkinter import Canvas

# 1. Create the main application window
import tkinter as tk
widthWin = 1200
heightWin = 900
root = tk.Tk()
root.title("Simple Grapher")
# 1. Create a Canvas widget
canvas = tk.Canvas(root, width=widthWin, height=heightWin, bg="white")
canvas.pack()

# 2. Draw a line: create_line(x1, y1, x2, y2, options...)
canvas.create_line(widthWin/2, 0, widthWin/2, heightWin, fill="black", width=2)
canvas.create_line(0, heightWin/2, widthWin, heightWin/2, fill="black", width=2)

root.mainloop()
##