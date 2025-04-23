import time
from cmu_graphics import *
from urllib.request import urlopen
from platform_1 import Platform
from Conversion import conversion
from minions_1 import Minions_1
import tkinter as tk # Refer to Citation 1 in citations.txt for this line
from PIL import Image
import requests
from io import BytesIO


def loadPilImage(url):
    # Loads a PIL image from a url
    return Image.open(urlopen(url)) 

imageURL = "https://t4.ftcdn.net/jpg/02/43/75/73/360_F_243757367_gBpS6R5c8DB7pL5gw9gi9KXlzFfbdZOA.jpg"
# Distance
def distance(x0, y0, x1, y1):
    return ((x1-x0)**2 + (y1-y0)**2) ** 0.5

#*****************************************************************       Title Screen        ************************************************************************************************
#********************************************************************************************************************************************************************************************
#*******************************************************************************************************************************************************************************************


# makes app the size of the screen
root = tk.Tk()
screenWidth = root.winfo_screenwidth()
screenHeight = root.winfo_screenheight()
root.destroy()
root = tk.Tk()
#Refer to Citation 1 in citations.txt for this block of code above


#****************************************************************** Main Drawing Code 
def onAppStart(app):
    
    #Background Image
    pil = loadPilImage(imageURL)
    app.backgroundImage = CMUImage(pil)
    app.heart = CMUImage(Image.open("src/heart_80x80_transparent.png"))
    app.test = CMUImage(Image.open("src/thrust1.png").convert("RGBA"))
    #Platforms
    app.platforms = [Platform(False, 0, 93, 100, 7, 0, 0, 0, "coral"),
                     Platform(True, 5, 55, 20, 3, 0, 35, 5,"lightSalmon"), 
                     Platform(True, 40, 65, 20, 3, 40, 70, 5,"lightSalmon"),
                     Platform(False, 75, 80, 30, 3, 0, 0, 0, "lightSalmon"),
                     Platform(True, 35, 40, 30, 3, 30, 80, 5, "lightSalmon"),
                     Platform(False, 80, 25, 20, 3, 0, 0, 0, "lightSalmon")]
    
    
    #move, x, y, width, height, left, right, speed, color

    app.minions = [Minions_1(15, 100, app.platforms[1]),
                   Minions_1(10, 80, app.platforms[2]),
                   Minions_1(10, 100, app.platforms[3]),
                   Minions_1(10, 100, app.platforms[3]),
                   Minions_1(15, 120, app.platforms[4])]
    #damage, health, plat

    app.minionSprite = [CMUImage(Image.open("src/Skeleton_Warrior_80x80.png")),
                        CMUImage(Image.open("src/Skeleton_Warrior_80x80_Frame2.png")),
                        CMUImage(Image.open("src/Skeleton_Warrior_80x80_Mirrored_Frame1 (1).png")),
                        CMUImage(Image.open("src/Skeleton_Warrior_80x80_Mirrored_Frame2 (1).png")),
                        CMUImage(Image.open("src/skeleton_idle.png")),
                        CMUImage(Image.open("src/skeleton_attack2.png")),
                        CMUImage(Image.open("src/skeleton_idle_mirrored.png")),
                        CMUImage(Image.open("src/skeleton_attack2_mirrored.png"))]
    app.stepsPerSecond = 50
    app.count = 0

    #astronaut variables
    #Refer to Citation 2 in citations.txt for more details on astronaut sprites
    app.astronauts = [CMUImage(Image.open("src/astronaut1.png")), 
                      CMUImage(Image.open("src/astronaut2.png")), 
                      CMUImage(Image.open("src/astronaut1_mirrored.png")),
                      CMUImage(Image.open("src/astronaut2_mirrored.png")),
                      CMUImage(Image.open("src/thrust1.png")),
                      CMUImage(Image.open("src/thrust1_mirrored.png"))]

    
    app.explosion = [CMUImage(Image.open("src/explosion_frame_1.png")),
                     CMUImage(Image.open("src/explosion_frame_2.png")),
                     CMUImage(Image.open("src/explosion_frame_3.png")),
                     CMUImage(Image.open("src/explosion_frame_4.png"))]

    app.flag = CMUImage(Image.open("src/flag.png"))
    

    #Player Properties
    app.spriteIndex = 0
    app.y = conversion(70, screenHeight)
    app.x = conversion(10, screenWidth)
    app.dx = 0
    app.dy = 1
    app.keyPressed = False
    app.dir = "right"
    app.gravity = 0.4
    app.allowedToMove = True
    app.pWidth = conversion(4, screenWidth)
    app.pHeight = conversion(5, screenWidth)
    app.hSize = conversion(3, screenWidth)
    app.health = 100
    app.damage = 40
    app.attack = False
    app.cooldown = 50
    app.allowAttack = True
    app.bossSequence = False
    app.bossFightPhase = False
    app.flagHeight = conversion(7, screenWidth)
    app.flagWidth = conversion(5, screenWidth)
    app.flagX = app.platforms[-1].x + app.platforms[-1].width/2
    app.flagY = app.platforms[-1].y - app.flagHeight
    app.cutsceneTimer = 0
    app.explosionSequence = False
    app.explosionSoundPlayed = False
    app.explosionFrameIndex = 0
    app.bossSpawned = False

    
def redrawAll(app):

    #drawBackground
    drawImage(app.backgroundImage, 0, 0, width = screenWidth, height = screenHeight)
    #drawPlatforms
    for plat in app.platforms:
        drawRect(plat.x, plat.y, plat.width, plat.height, fill = plat.color)
    #drawMinions
    drawImage(app.astronauts[app.spriteIndex], app.x, app.y, height = app.pHeight, width = app.pWidth)
    for mini in app.minions:
        drawImage(app.minionSprite[mini.spriteIndex], mini.x, mini.y, height = mini.height, width = mini.width)
        drawRect(mini.x , mini.y, max(1, mini.health//2),conversion(0.5, screenHeight), fill = "green")
    #drawHearts
    for i in range(((app.health-1)//20) + 1):
        drawImage(app.heart, app.hSize + app.hSize * i, app.hSize *3, width = app.hSize, height = app.hSize)
    drawLabel("Health", app.hSize * 3.5, app.hSize * 2.5, size=20, fill="white")
    #drawCooldownBar
    drawLabel("Cooldown", app.hSize * 7 + (5 * app.hSize) / 2, app.hSize * 2.5, size=20, fill="white")
    drawRect(app.hSize * 7, app.hSize * 3, int(5 * app.hSize * app.cooldown // 50+ 1), app.hSize, fill="red")
    drawRect(app.hSize *7, app.hSize *3, 50 * app.hSize/10, app.hSize, fill = None, border = "white")
    if(not app.bossFightPhase):
        drawImage(app.flag, app.flagX - app.flagWidth/2, app.flagY, width = app.flagWidth,height = app.flagHeight)
#cutscene

    
    #drawImage(app.test, conversion(50, screenWidth), conversion(50, screenHeight), width = conversion(10, screenWidth), height = conversion(5, screenWidth))
def onKeyHold(app, key):
    app.keyPressed = True
    if(app.allowedToMove):
        if("left" in key):
            app.x -=7
            app.dir = "left"
        if("right" in key):
            app.x +=7
            app.dir = "right"

def onKeyPress(app, key):
    if("up" in key):
        for plat in app.platforms:
                playerBottom = app.y + app.pHeight
                platformTop = plat.y

                # Check if touching platform and standing on top
                if plat.isTouching(app.x, app.y, app.pWidth, app.pHeight):
                    if abs(playerBottom - platformTop) <= 10 and app.dy == 0:
                        app.dy = -15
    if("space" in key):
        if(not app.bossSequence):
            nearbyMinions = [mini for mini in 
                             app.minions if 
                             abs(mini.y - app.y) < 100] #check Citations
        else:
            nearbyMinions = [app.boss]
        #attacking
        if(app.allowAttack):
            app.attack = True
            if(app.dir == "left"):
                app.spriteIndex = 5
                app.x -= conversion(6, screenWidth)
            elif(app.dir == "right"):
                app.spriteIndex = 4
            if(app.spriteIndex == 4 or app.spriteIndex == 5):
                app.pWidth = conversion(10, screenWidth)
            for mini in nearbyMinions:
                if mini.isTouching(app.x, app.y, app.pWidth, app.pHeight):
                    mini.health -= app.damage
            app.cooldown = 50
            
def onKeyRelease(app, key):
    app.keyPressed = False
    if app.attack and app.spriteIndex == 5:
        app.x += conversion(6, screenWidth)
    app.attack = False
    app.pWidth = conversion(4, screenWidth)
    
def onStep(app):
    app.count +=1 

    #checks if player reached flag
    if(isTouching(app, app.flagX, app.flagY, app.flagWidth, app.flagHeight)):
        app.bossFightPhase = True

    #code for attack cooldown
    if(app.cooldown > 0):
        app.cooldown -= 1
        app.allowAttack = False
    elif(app.cooldown == 0):
        app.allowAttack = True
    
    # prevent lag
    if(app.count == 36):
        app.count = 0

     
    #moves the platforms
    for plat in app.platforms:
        if(plat.move):
            plat.movePlatform()
            if(plat.x <= plat.left or plat.x + plat.width >= plat.right):
                plat.changeDirection()       


    #creates the animation and direction of astronaut based on key Pressed
    if(not app.attack):
        if(app.keyPressed):  
            if(app.dir == "left"):
                if(app.count % 6 == 0):
                    app.spriteIndex = (app.spriteIndex+1) % 2 + 2
            elif(app.dir == "right"):
                if(app.count % 6 == 0):
                    app.spriteIndex = (app.spriteIndex+1) % 2 
        else:
            if(app.dir == "right"):
                app.spriteIndex = 0
            else:
                app.spriteIndex = 2
    app.dy += app.gravity 
    app.y += app.dy

    #checks for player and platform interactions
    nearby = [plat for plat in app.platforms if abs(plat.y - app.y) < 100] #see Citations for this
    for plat in nearby:
        if plat.isTouching(app.x, app.y, app.pWidth, app.pHeight):
            playerBottom = app.y + app.pHeight
            playerTop = app.y
            platformTop = plat.y
            platformBottom = plat.y + plat.height
            playerRight = app.x + app.pWidth
            playerLeft = app.x
            platLeft = plat.x
            platRight = plat.x + plat.width

            # LANDING on top of platform
            if abs(playerRight - platLeft) < 15:
                app.x = plat.x - app.pWidth
                app.allowedToMove = False

            elif 0 <= (playerBottom - platformTop) <= max(app.dy, 15) and app.dy >= 0:
                app.y = plat.y - app.pHeight
                app.dy = 0
                app.allowedToMove = True
                app.x += plat.speed  # move with platform
            # Hitting right side of platform
            elif abs(platRight - playerLeft) < 15:
                app.x = plat.x + plat.width
                app.allowedToMove = False

            # Hitting head on underside of platform
            elif abs(playerTop - platformBottom) < 15:
                app.y = platformBottom
                app.dy = 0
        app.allowedToMove = True

    #Minion removal when minion dies
    app.minions = [mini for mini in app.minions if mini.health > 0] # See citations 

    #Minion Movement
    for mini in app.minions:
        if mini.plat.move:
            mini.x += mini.plat.speed
        if(mini.playerOnSameY(app.y + app.pHeight)):
            mini.chasePlayer(app.x, app.pWidth)
            if (mini.tryAttack(app.x, app.pWidth) and not app.attack):
                app.health -= mini.damage  # damage the player
                app.health = max(app.health, 0)
        else:
            mini.passiveWalk()
        mini.updateCooldown()
        mini.updateAnimation()

#****************After Phase 1 code*****************

    if app.bossFightPhase and not app.bossSpawned:
    # switch to boss phase ONCE
        app.platforms = [Platform(False, 0, 93, 100, 7, 0, 0, 0, "coral"),
                         Platform(True, 0, 75, 20, 3, 0, 35, 5, "lightSalmon"),
                         Platform(True, 78, 75, 20, 3, 65, 100, 5, "lightSalmon"),
                         Platform(True, 35, 60, 20, 3, 35, 65, 5, "lightSalmon")]
        app.minions = [Minions_1(30, 300, app.platforms[0]),
                       Minions_1(10, 100, app.platforms[1]),
                       Minions_1(100, 100, app.platforms[3])]
        app.minionSprite = [CMUImage(Image.open("src/walk1.png")),
            CMUImage(Image.open("src/walk2.png")),
            CMUImage(Image.open("src/walk1_m.png")),
            CMUImage(Image.open("src/walk2_m.png")),
            CMUImage(Image.open("src/slash1.png")),
            CMUImage(Image.open("src/slash2.png")),
            CMUImage(Image.open("src/slash1_m.png")),
            CMUImage(Image.open("src/slash2_m.png"))]
        
        app.health = 100
        app.bossSpawned = True
        
#*****************************************************

def isTouching(app, x, y, width, height):
        appBottom = app.y + app.pHeight
        otherbottom = y + height
        appRight = app.x + app.pWidth
        otherRight = x + width
        if(appBottom >= y and otherbottom >= app.y and app.x <= otherRight and x <= appRight):
            return True
        return False
runApp(width=screenWidth, height=screenHeight)

