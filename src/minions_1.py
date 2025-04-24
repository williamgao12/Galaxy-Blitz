from Conversion import conversion
import tkinter as tk # Refer to Citation 1 in citations.txt for this line
import random

# makes app the size of the screen
def getScreenSize():
    root = tk.Tk()
    screenWidth = root.winfo_screenwidth()
    root.destroy()
    root = tk.Tk()
    return screenWidth


class Minions1:
    #plat is the platform the minion will stay on
    def __init__(self, damage, health, plat):
        screenWidth= getScreenSize()
        self.width = conversion(5, screenWidth)
        self.height = conversion(6, screenWidth)
        self.damage = damage
        self.health = health
        self.plat = plat
        self.direc = 1
        self.y = plat.y - self.height
        self.x = plat.x + plat.width/random.randrange(2, 6) + plat.width/3
        self.spriteIndex = 0
        self.frameCount = 0
        self.attack = False
        self.attackCooldown = 0
        self.speed = 3

    def playerOnSameY(self, playerBottomLeft):
        #checks if the player is on the same Y axis +-30
        return abs(playerBottomLeft - self.plat.y) < 30
    
    def chasePlayer(self, playerX, playerWidth):
        minionCenter = self.x + self.width / 2
        playerCenter = playerX + playerWidth / 2
        #chases when player to the left of the minion
        if playerCenter +  playerWidth / 2 < minionCenter - self.width / 2:
            self.speed = 5 
            self.direc = -1 
            if self.x - self.speed >= self.plat.x:
                self.x -= self.speed
            else:
                self.attack = True
        #chases when player to the right of the minion
        elif playerCenter -playerWidth/2 > minionCenter + self.width/2:
            self.speed = 5
            self.direc = 1
            if self.x + self.width + self.speed <= self.plat.x+self.plat.width:
                self.x += self.speed

    def passiveWalk(self):
        self.speed = 3
        nextX = self.x + self.speed * self.direc

    # If moving right, check if the right edge will go beyond the platform
        if self.direc == 1 and nextX + self.width > self.plat.x + self.plat.width:
            self.direc = -1
    # If moving left, check if the left edge will go before the platform
        elif self.direc == -1 and nextX < self.plat.x:
            self.direc = 1
    #moves after adjusting direction
        self.x += self.speed * self.direc
    
    def updateAnimation(self):
        screenWidth = getScreenSize()
        self.frameCount += 1
        self.width = conversion(5, screenWidth)
        self.height = conversion(6, screenWidth)
        if(self.attack):
            #cycles through attacking animation
            if self.frameCount % 6 == 0:
                if self.direc == 1:
                    self.width = conversion(7, screenWidth)
                    self.spriteIndex = (self.spriteIndex + 1) % 2 + 4
                else:
                    self.spriteIndex = (self.spriteIndex + 1) % 2 + 6
        else:
            #cycles through walking animation
            if self.frameCount % 6 == 0:
                if self.direc == 1:
                    self.spriteIndex = (self.spriteIndex + 1) % 2
                else:
                    self.spriteIndex = (self.spriteIndex + 1) % 2 + 2


    def tryAttack(self, playerX, playerWidth):
        # Only attack if close enough and not in cooldown
        if self.attackCooldown == 0:
            leftEdge = self.x
            rightEdge = self.x + self.width
            playerRight = playerX + playerWidth
            # Check if minion overlaps player horizontally
            if (playerRight >= leftEdge and playerX <= rightEdge):
                self.attack = True
                self.attackCooldown = 30  # cooldown for 30 frames
                return True
        return False

    def updateCooldown(self):
        if self.attackCooldown > 0:
            self.attackCooldown -= 1
        else:
            self.attack = False

    def isTouching(self, x, y, width, height):
        selfBottom = self.y + self.height
        otherbottom = y + height
        selfRight = self.x + self.width
        otherRight = x + width
        if(selfBottom >= y and otherbottom >= self.y 
           and self.x <= otherRight and x <= selfRight):
            return True
        return False






    
    
