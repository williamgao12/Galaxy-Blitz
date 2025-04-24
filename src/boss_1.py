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


class Boss_1:
    #plat is the platform the minion will stay on
    def __init__(self, damage, health, plat):
        self.width = conversion(5, screenWidth)
        self.height = conversion(6, screenWidth)
        self.damage = damage
        self.health = health
        self.plat = plat
        self.dir = 1
        self.y = plat.y - self.height
        self.x = plat.x + plat.width/random.randrange(2, 6) + plat.width/3
        self.spriteIndex = 0
        self.frameCount = 0
        self.attack = False
        self.attackCooldown = 0
        self.speed = 3
        self.maxHealth = health
        self.blockChance = 0.15    # base 15% to block
        self.blockCooldown = 0       # frames until next block possible
        self.blockDuration = 0       # frames to hold the block pose
        self.blocking = False  


    def playerOnSameY(self, playerBottomLeft):
        #checks if the player is on the same Y axis +-30
        return abs(playerBottomLeft - self.plat.y) < 30
    
    def chasePlayer(self, playerX, playerWidth):
        minionCenter = self.x + self.width / 2
        playerCenter = playerX + playerWidth / 2
        #chases when player to the left of the minion
        if playerCenter +  playerWidth / 2 < minionCenter - self.width / 2:
            self.speed = 5 
            self.dir = -1 
            if self.x - self.speed >= self.plat.x:
                self.x -= self.speed
            else:
                self.attack = True
        #chases when player to the right of the minion
        elif playerCenter -playerWidth/2 > minionCenter + self.width/2:
            self.speed = 5
            self.dir = 1
            if self.x + self.width + self.speed <= self.plat.x + self.plat.width:
                self.x += self.speed

    def passiveWalk(self):
        self.speed = 3
        nextX = self.x + self.speed * self.dir

    # If moving right, check if the right edge will go beyond the platform
        if self.dir == 1 and nextX + self.width > self.plat.x + self.plat.width:
            self.dir = -1
    # If moving left, check if the left edge will go before the platform
        elif self.dir == -1 and nextX < self.plat.x:
            self.dir = 1
    #moves after adjusting direction
        self.x += self.speed * self.dir
    
    def updateAnimation(self):
        self.frameCount += 1
        self.width = conversion(5, screenWidth)
        self.height = conversion(6, screenWidth)
        if(self.attack):
            #cycles through attacking animation
            if self.frameCount % 6 == 0:
                if self.dir == 1:
                    self.width = conversion(7, screenWidth)
                    self.spriteIndex = (self.spriteIndex + 1) % 2 + 4
                else:
                    self.spriteIndex = (self.spriteIndex + 1) % 2 + 6
        else:
            #cycles through walking animation
            if self.frameCount % 6 == 0:
                if self.dir == 1:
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

    def isTouching(self, x, y, width, height):
        selfBottom = self.y + self.height
        otherbottom = y + height
        selfRight = self.x + self.width
        otherRight = x + width
        if(selfBottom >= y and otherbottom >= self.y and self.x <= otherRight and x <= selfRight):
            return True
        return False
    def tryBlock(self):
        """Call when player swings. Returns True if boss blocks."""
        if self.blockCooldown > 0:
            return False
        # scale up as boss loses health
        frac = 1 - (self.health / self.maxHealth)
        chance = self.blockChance * (1 + 0.5 * frac)
        if random.random() < chance:
            self.blocking      = True
            self.blockDuration = 15    # hold block pose 15 frames
            self.blockCooldown = 60    # then recharge 60 frames
            return True
        return False

    def updateBlock(self):
        """Tick down block timers every frame."""
        if self.blockDuration > 0:
            self.blockDuration -= 1
        else:
            self.blocking = False

        if self.blockCooldown > 0:
            self.blockCooldown -= 1






    
    
