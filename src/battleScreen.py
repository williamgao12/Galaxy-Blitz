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
    app.test = ""
    #Platforms
    app.platforms = [Platform(True, 31, 30, 30, 3, 30, 70, 5,"lightSalmon"), 
                     Platform(True, 21, 60, 30, 3, 20, 70, 5,"lightSalmon"),
                     Platform(False, 70, 75, 30, 3, 0, 0, 0, "lightSalmon"),
                     Platform(False, 0, 93, 100, 7, 0, 0, 0, "coral")]
    #move, x, y, width, height, left, right, speed, color

    app.minions = [Minions_1(10, 100, app.platforms[1]),
                   Minions_1(10, 100, app.platforms[2]),
                   Minions_1(10, 100, app.platforms[3])]
    #speed, damage, health, plat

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
                      CMUImage(Image.open("src/astronaut2_mirrored.png"))]
    

    app.spriteIndex = 0
    app.y = conversion(88, screenHeight)
    app.x = conversion(10, screenWidth)
    app.dy = 1
    app.keyPressed = False
    app.dir = "right"
    app.gravity = 0.5
    app.pWidth = conversion(4, screenWidth)
    app.pHeight = conversion(5, screenWidth)
    app.hSize = conversion(3, screenWidth)
    app.health = 100
    

def redrawAll(app):
    drawImage(app.backgroundImage, 0, 0, width = screenWidth, height = screenHeight)
    for plat in app.platforms:
        drawRect(plat.x, plat.y, plat.width, plat.height, fill = plat.color)
    drawImage(app.astronauts[app.spriteIndex], app.x, app.y, height = app.pHeight, width = app.pWidth)
    for mini in app.minions:
        drawImage(app.minionSprite[mini.spriteIndex], mini.x, mini.y, height = mini.height, width = mini.width)
    
    for i in range(((app.health-1)//20) + 1):
        drawImage(app.heart, app.hSize + app.hSize * i, app.hSize, width = app.hSize, height = app.hSize)

 
    #drawImage(app.test, conversion(50, screenWidth), conversion(50, screenHeight), width = conversion(8, screenWidth), height = conversion(8, screenWidth))
def getHeartsLeft(app):
    100 // app.hearts
def onKeyHold(app, key):
    app.keyPressed = True
    if("left" in key):
        app.x -=7
        app.dir = "left"
    if("right" in key):
        app.x +=7
        app.dir = "right"

def onKeyPress(app, key):
    if("up" in key):
        #checks if the player is standing on the ground before allowing a jumping animation
        for plat in app.platforms:
            if(plat.isTouching(app.x, app.y, app.pWidth, app.pHeight)):
                app.dy -=15

def onKeyRelease(app, key):
    app.keyPressed = False

def onStep(app):
    
    app.count +=1 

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
    if(app.keyPressed):  
        if(app.dir == "left"):
            if(app.count % 6 == 0):
                app.spriteIndex = (app.spriteIndex+1) % 2 + 2
        else:
            if(app.count % 6 == 0):
                app.spriteIndex = (app.spriteIndex+1) % 2
    else:
        if(app.dir == "right"):
            app.spriteIndex = 0
        else:
            app.spriteIndex = 2
    app.dy += app.gravity 
    app.y += app.dy
    for plat in app.platforms:
        if(plat.isTouching(app.x, app.y, app.pWidth, app.pHeight)):
            #checks if the player bumps their head and modifies physics
            if(app.y+app.height > plat.y):
                app.dy = -app.dy
            #checks if the player is on top of the platform
            if(app.y < plat.y):
                app.y = plat.y - app.pHeight
                app.dy = 0
                app.x +=plat.speed
    #Minion Movement
    for mini in app.minions:
        if mini.plat.move:
            mini.x += mini.plat.speed
        if(mini.playerOnSameY(app.y + app.pHeight)):
            mini.chasePlayer(app.x, app.pWidth)
            if mini.tryAttack(app.x, app.pWidth):
                app.health -= mini.damage  # damage the player
                app.health = max(app.health, 0)
        else:
            mini.passiveWalk()
        mini.updateCooldown()
        mini.updateAnimation()

    

        

    

runApp(width=screenWidth, height=screenHeight)

