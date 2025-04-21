from Conversion import conversion
import tkinter as tk # Refer to Citation 1 in citations.txt for this line

# makes app the size of the screen
root = tk.Tk()
screenWidth = root.winfo_screenwidth()
screenHeight = root.winfo_screenheight()
root.destroy()
root = tk.Tk()

class Minions_1:
    def __init__(self, speed, damage, health, plat):
        self.width = conversion(3.25, screenWidth)
        self.height = conversion(7.5, screenHeight)
        self.damage = speed
        self.speed = damage
        self.health = health
        self.platform = plat

    def playerOnSameX(self, playerX):
        return 
