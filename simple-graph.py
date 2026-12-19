import tkinter as tk
class Point:
  def __init__(self, canvas, x, y):
    self.canvas = canvas
    self.x = x
    self.y = y
    radius = 5
    canvas.create_oval(self.x - radius, self.y - radius, self.x + radius, self.y + radius, fill="Black")
  def coordinateText(self, xcoor, ycoor):
    textBox = tk.Text(self.canvas, height=0, width=20, wrap="word")
    textBox.pack(padx=0, pady=0)
    textBox.place(x=self.x, y=self.y)
    textBox.insert(tk.END, f"x = {xcoor}, y = {ycoor}")
class Grid:
  def __init__(self, canvas, x1, y1, x2, y2, widthWin, heightWin):
    self.canvas = canvas
    self.x1 = x1
    self.y1 = y1
    self.x2 = x2
    self.y2 = y2
    self.widthWin = widthWin
    self.heightWin = heightWin
    canvas.create_line(self.x1, self.y1, self.x2, self.y2, fill="black", width=2)

  def gridLines(self):
    scale = 100
    lineLength = 10
    if self.y1 == 0:
      for i in range(int(self.widthWin / scale)): #vertical line
        self.canvas.create_line(scale * i,self.heightWin / 2 + lineLength,scale * i,self.heightWin / 2 - lineLength)
    elif self.x1 == 0:
      for i in range(int(self.heightWin / scale)):
        self.canvas.create_line(self.widthWin / 2 - lineLength,scale * i,self.widthWin / 2 + lineLength,scale * i)
def transformCoors(x,y):
  widthWin = 1200
  heightWin = 800
  return (x + widthWin/2, -y + heightWin/2)
def main():
  # 1. Create the main application window
  widthWin = 1200
  heightWin = 800
  root = tk.Tk()
  root.title("Simple Grapher")
  canvas = tk.Canvas(root, width=widthWin, height=heightWin, bg="white")
  canvas.pack()
  # 2. Draw a line: create_line(x1, y1, x2, y2, options...)
  Grid(canvas, widthWin/2, 0, widthWin/2, heightWin, widthWin, heightWin).gridLines()
  Grid(canvas, 0, heightWin / 2, widthWin, heightWin / 2, widthWin, heightWin).gridLines()

  Point(canvas, transformCoors(-500,-300)[0], transformCoors(-500,-300)[1])
  Point(canvas, transformCoors(-400,-200)[0], transformCoors(-400,-200)[1])
  Point(canvas, transformCoors(-300, -100)[0], transformCoors(-300, -100)[1])


  root.mainloop()
if __name__ == '__main__':
    main()