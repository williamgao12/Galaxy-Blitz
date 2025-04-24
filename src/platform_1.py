from Conversion import conversion
import tkinter as tk # Refer to Citation 1 in citations.txt for this line

# makes app the size of the screen

class Platform:
    def __init__(self, move, x, y, width, 
                 height, left, right, speed, color):
        root = tk.Tk()
        screenWidth = root.winfo_screenwidth()
        screenHeight = root.winfo_screenheight()
        root.destroy()
        root = tk.Tk()
        self.move = move
        self.x = conversion(x, screenWidth)
        self.y = conversion(y, screenHeight)
        self.width = conversion(width, screenWidth)
        self.height = conversion(height, screenHeight)
        self.speed = speed
        self.left = conversion(left, screenWidth)
        self.right = conversion(right, screenWidth)
        self.color = color
    def isTouching(self, x, y, width, height):
        selfBottom = self.y + self.height
        otherbottom = y + height
        selfRight = self.x + self.width
        otherRight = x + width
        if(selfBottom >= y and otherbottom >= self.y 
           and self.x <= otherRight and x <= selfRight):
            return True
        return False
    def movePlatform(self):
        self.x += self.speed
    def changeDirection(self):
        self.speed *= -1
    