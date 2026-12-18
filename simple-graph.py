import tkinter as tk
class Point():
  def __init__(self, canvas, x, y):
    self.canvas = canvas
    self.x = x
    self.y = y
    radius = 5
    canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill="Black")
  def coordinateText(self, xcoor, ycoor):
    textBox = tk.Text(self.canvas, height=0, width=20, wrap="word")
    textBox.pack(padx=0, pady=0)
    textBox.place(x=self.x, y=self.y)
    textBox.insert(tk.END, f"x = {xcoor}, y = {ycoor}")
class Grid():
  def __init__(self):
    pass

def main():
  # 1. Create the main application window
  widthWin = 1200
  heightWin = 900
  root = tk.Tk()
  root.title("Simple Grapher")
  canvas = tk.Canvas(root, width=widthWin, height=heightWin, bg="white")
  canvas.pack()

  # 2. Draw a line: create_line(x1, y1, x2, y2, options...)
  canvas.create_line(widthWin/2, 0, widthWin/2, heightWin, fill="black", width=2)
  canvas.create_line(0, heightWin/2, widthWin, heightWin/2, fill="black", width=2)
  xcoor = -500
  ycoor = -300
  xtransform = xcoor + widthWin/2
  ytransform = -ycoor + heightWin/2

  p1 = Point(canvas, xtransform, ytransform)
  p1.coordinateText(xcoor, ycoor)

  root.mainloop()
if __name__ == '__main__':
    main()