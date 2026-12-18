import tkinter as tk
from tkinter import Canvas

# 1. Create the main application window
import tkinter as tk
widthWin = 1200
heightWin = 900
root = tk.Tk()
root.title("Simple Grapher")
canvas = tk.Canvas(root, width=widthWin, height=heightWin, bg="white")
canvas.pack()

class Point():
  def __init__(self, canvas, x, y):
    self.canvas = canvas
    self.x = x
    self.y = y
    radius = 5
    canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill="Black")

# 2. Draw a line: create_line(x1, y1, x2, y2, options...)
canvas.create_line(widthWin/2, 0, widthWin/2, heightWin, fill="black", width=2)
canvas.create_line(0, heightWin/2, widthWin, heightWin/2, fill="black", width=2)

xcoor = -500
ycoor = -300
p1 = Point(canvas, xcoor + widthWin/2, -ycoor + heightWin/2)

root.mainloop()
