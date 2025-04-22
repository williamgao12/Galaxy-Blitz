from Conversion import conversion
import tkinter as tk # Refer to Citation 1 in citations.txt for this line
from platform_1 import Platform
import random

# makes app the size of the screen
root = tk.Tk()
screenWidth = root.winfo_screenwidth()
screenHeight = root.winfo_screenheight()
root.destroy()
root = tk.Tk()


class Minions_1:
    #plat is the platform the minion will stay on
    def __init__(self, speed, damage, health, plat):
        self.width = conversion(5, screenWidth)
        self.height = conversion(6, screenWidth)
        self.damage = damage
        self.speed = speed
        self.health = health
        self.plat = plat
        self.dir = 1
        self.y = plat.y - self.height
        self.x = plat.x + plat.width/2
        self.spriteIndex = 0
        self.frameCount = 0

    def playerOnSameY(self, playerBottomLeft):
        #checks if the player is on the same Y axis +-30
        return abs(playerBottomLeft - self.plat.y) < 30
    
    def chasePlayer(self, playerX, playerWidth):
        minionCenter = self.x + self.width / 2
        playerCenter = playerX + playerWidth / 2
        if playerCenter +  playerWidth / 2 < minionCenter - self.width / 2:
            self.dir = -1
            if self.x - self.speed >= self.plat.x:
                self.x -= self.speed
        elif playerCenter -playerWidth/2 > minionCenter + self.width/2:
            self.dir = 1
            if self.x + self.width + self.speed <= self.plat.x + self.plat.width:
                self.x += self.speed
        #if the player hits the end of the platform it switches directions

    def passiveWalk(self):
        nextX = self.x + self.speed * self.dir

    # If moving right, check if the right edge will go beyond the platform
        if self.dir == 1 and nextX + self.width > self.plat.x + self.plat.width:
            self.dir = -1
    # If moving left, check if the left edge will go before the platform
        elif self.dir == -1 and nextX < self.plat.x:
            self.dir = 1

    # Now move after adjusting direction
        self.x += self.speed * self.dir
        # if (self.x + self.width >= self.plat.x + self.plat.width) or (self.x <= self.plat.x):
        #     self.dir *= -1
        # self.x += self.speed * self.dir
    
    def updateAnimation(self):
        self.frameCount += 1
        if self.frameCount % 6 == 0:
            if self.dir == 1:
                self.spriteIndex = (self.spriteIndex + 1) % 2
            else:
                self.spriteIndex = (self.spriteIndex + 1) % 2 + 2
    
    def onLeftOfPlayer(self, playerX):
        return abs(self.x + self.width - playerX) <= 3

    def onRightOfPlayer(self, playerX, playerWidth):
        return abs(self.x - playerX + playerWidth) <= 3







    
    
