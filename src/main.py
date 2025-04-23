from cmu_graphics import *
import time
import random
import tkinter as tk # Refer to Citation 1 in citations.txt for this line
from PIL import Image
from urllib.request import urlopen
import os
import sys
from io import BytesIO
from minions_1 import Minions_1
from platform_1 import Platform


def loadPilImage(url):
    # Loads a PIL image from a url
    return Image.open(urlopen(url)) 

imageURLEarth = "https://raw.githubusercontent.com/Dexpressoo/" \
"Charles-Hu---15-112-TP/refs/h" \
"eads/main/earth-ball-planet-isolated_2" \
"3-2151806117-removebg-preview.png"
imageURLSaturn = "https://raw.githubusercontent.com" \
"/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/stun" \
"ning-3d-render-ringed-planet-celestial-body-cosmic-wonder" \
"_191095-79308-removebg-preview.png"
imageURL = "https://t4.ftcdn.net/jpg/02/43/75/73/360_F_243757367_gBpS6R5c8DB7pL5gw9gi9KXlzFfbdZOA.jpg"
# Distance
def distance(x0, y0, x1, y1):
    return ((x1-x0)**2 + (y1-y0)**2) ** 0.5


#converting the size of shapes and objects
def conversion(percentage, fullValue):
    return (percentage/100) * fullValue

# makes app the size of the screen
def getScreenSize():
    root = tk.Tk()
    screenWidth = root.winfo_screenwidth()
    screenHeight = root.winfo_screenheight()
    root.destroy()
    return screenWidth, screenHeight

    

#*
def onAppStart(app):
    app.stepsPerSecond = 60
    app.sW, app.sH = getScreenSize()
    #reset sound to prevent crashing
    if hasattr(app, 'sound'):
        app.sound.pause()
    if hasattr(app, 'deathSound'):
        app.deathSound.pause()
    
    #Menu Screen
    app.screen = 'menu'

    #Number of generated asteroids
    app.activeAsteroids = []

    #sound
    file = 'space_music.mp3'
    app.sound = Sound(file)
    app.sound.play(loop = True)

    #Game over screen
    gameOver = "gameOver.mp3"
    app.deathSound = Sound(gameOver)

    #images
    pil2 = loadPilImage(imageURLEarth)
    pil3 = loadPilImage(imageURLSaturn)
    app.backgroundImage = CMUImage(Image.open("src/backgroundImage.png"))
    app.backgroundImage2 = CMUImage(Image.open("src/backgroundImage2.png"))
    app.earth = CMUImage(pil2)
    app.saturn = CMUImage(pil3)

    #Rectangle Size
    app.cx = app.width/2
    app.cy = app.height/2

    app.rectWidth = app.width * 0.83
    app.rectHeight = app.height*0.90
    app.buttonW = app.height * 0.15
    app.buttonH = app.height * 0.1
    app.floatRange = 15
    app.stepsPerSecond = 10
    #Background Image
    pil = loadPilImage("https://raw.githubusercontent.com/" 
    "Dexpressoo/Charles-Hu---15-112-TP/refs/heads/" 
    "main/wmremove-transformed.jpeg")
    app.imgW, app.imgH = pil.size
    
    #app.earthUrl =
    pil = loadPilImage("https://raw.githubusercontent.com/Dexpressoo/" 
    "Charles-Hu---15-112-TP/refs/" 
    "heads/main/wmremove-transformed.jpeg")
    app.earthX, app.earthY = app.width * 0.15, app.height * 0.2
    app.earthDY = 2
    app.earthBaseY = app.earthY
    
    #app.saturnURL =
    pil = loadPilImage("https://raw.githubusercontent.com/Dexpressoo/" 
    "Charles-Hu---15-112-TP/refs/heads/main/stunning-3d-render"
    "-ringed-planet-celestial-body-cosmic-wonder" 
    "_191095-79308-removebg-preview.png")
    app.saturnX, app.saturnY = app.width * 0.55, app.height * 0.2
    size = conversion(30, app.width)
    app.sWidth, app.sHeight = size, size
    app.eWidth, app.eHeight = size, size
    app.saturnDY = 3.5
    app.saturnBaseY = app.saturnY

    app.astronaut2 = CMUImage(Image.open("src/" 
    "astronaut_spaceship.png"))
    app.astronaut = CMUImage(Image.open("src/ast" 
    "ronaut.png"))

    app.arrow = CMUImage(Image.open("src/noArrow.png"))

    app.pWidth = conversion(6, app.sW)
    app.pHeight = conversion(6.5, app.sW)
    app.y = conversion(88, app.sH)
    app.y2 = conversion(50, app.sH)
    app.x = conversion(46, app.sW)
    app.x2 = conversion(10, app.sW)

    app.vx2 = 0
    app.vy2 = 0

    app.vx = 0
    app.vy = 0
    app.speed = 15
    
    app.hSize = conversion(3, app.sW)
    app.health = 90
    app.heart = CMUImage(Image.open("src/heart_80" 
    "x80_transparent.png"))

    app.asteroids = [CMUImage(Image.open("src/Asteroid1.png")),
                    CMUImage(Image.open("src/Asteroid2.png")),
                    CMUImage(Image.open("src/Asteroid3.png")),
                    CMUImage(Image.open("src/Asteroid4.png")),
                    CMUImage(Image.open("src/Asteroid5.png")),
                    CMUImage(Image.open("src/Asteroid6.png")),
                    CMUImage(Image.open("src/Asteroid7.png")),
                    CMUImage(Image.open("src/Asteroid8.png")),
                    CMUImage(Image.open("src/Asteroid9.png"))
                    ]
    app.totalAsteroids = []

    app.spriteIndex = 0

    app.survivalTime = 0
    app.tutorialTime = 0

    app.transitioning = False
    app.transition = False
    app.fadeScreen = 0
    app.fadeScreen2 = 0
    app.unFadeScreen = 100

    app.planetX = app.width 
    app.planetY = 0 
    app.planetSpeed = 5
    app.csPlanet = None

    app.arrowImages = {
      'none': CMUImage(Image.open("src/noArrow.png")),
      'up':   CMUImage(Image.open("src/upArrow.png")),
      'down': CMUImage(Image.open("src/downArrow.png")),
      'left': CMUImage(Image.open("src/leftArrow.png")),
      'right':CMUImage(Image.open("src/rightArrow.png")),
    }
    app.arrow = app.arrowImages['none']
    app.arrowL = app.width * 0.7 
    app.arrowT = app.height/3
    app.arrowD = None


def asteroidOverlapping(app, newY, newHeight):
    for asteroid in app.activeAsteroids:
        ay = asteroid['y']
        ah = asteroid['height']
        if (newY < ay + ah) and (newY + newHeight > ay):
            return True
    return False

def checkCollision(x1, y1, w1, h1,
                    x2, y2, w2, h2):
    cx1, cy1 = x1 + w1/2, y1 + h1/2
    cx2, cy2 = x2 + w2/2, y2 + h2/2
    r1 = min(w1, h1) / 2
    r2 = min(w2, h2) / 2
    return distance(cx1, cy1, cx2, cy2) < (r1 + r2)


def spawnAsteroids(app):
    width = random.randint(50,800)
    height = width
    tries = 0
    while True:
        y = random.randint(0, app.height - height)
        if not asteroidOverlapping(app, y, height) or tries > 100:
            break
        tries += 1
    asteroid = {
        'x': app.width + random.randint(0,500),
        'y': y,
        'width': width,
        'height': height,
        'speed': random.randint(15, 40),
    }
    return asteroid

def getHeartsLeft(app):
    90 // app.hearts

def redrawAll(app):

    if app.screen == 'menu':
        drawImage(app.backgroundImage,0,0, width = app.width,
                   height = app.height)
        #likePill = loadPill(app.EarthUrl)

        earthBtnX = app.width * 0.21
        earthBtnY = app.height * 0.75
        drawRect(earthBtnX, earthBtnY, app.width * 0.125,
                 app.height*0.0725, fill = 'gray')
        earthLabelX = app.width * 0.27
        earthLabelY = app.height * 0.79
        drawLabel("Press for Earth",earthLabelX,
                   earthLabelY, size = conversion(1.7, app.width), 
                   font = "orbitron", bold = True)

        saturnBtnX = app.width * 0.64
        saturnBtnY = app.height * 0.75
        drawRect(saturnBtnX, saturnBtnY, app.width * 0.126,
                 app.height*0.0725, fill = 'gray')
        saturnLabelX = app.width * 0.7
        saturnLabelY = app.height * 0.79
        drawLabel("Press for Saturn",saturnLabelX,
                   saturnLabelY,size = conversion(1.5, app.width),
                     font = "orbitron", bold = True)

        drawLabel(" Space Game", app.cx , app.height * 0.03,
                   fill = 'blue', size = conversion(4, app.width),
                     border = 'black', borderWidth = 2, font = "orbitron")

        drawImage(app.earth, app.earthX, app.earthY, 
                  width = app.eWidth, height = app.eHeight)

        drawImage(app.saturn, app.saturnX, app.saturnY, 
                  width = app.sWidth, height = app.sHeight)

        drawImage(app.astronaut, app.x, app.y,
                   height = app.pHeight, width = app.pWidth)

    if app.screen == "tutorial":
        drawRect(0,0,app.width, app.height, fill= 'grey')
        drawImage(app.astronaut2, app.x2, app.y2,
                    height = app.pHeight, width = app.pWidth)
        drawRect(app.width * 0.45 , app.height * 0.2,
                    app.width * 0.5, app.height * 0.35, fill = "lightGray")
        drawLabel("Use the arrow keys to move",
                    app.width * 0.7 , app.height/4, font = "orbitron", size = 60)
        drawImage(app.arrow, app.arrowL, app.arrowT,
                    width = app.width/10, height = app.height/6 )

        if app.transition == True:
            drawRect(0,0, app.width, app.height,
                        fill = 'black', opacity = app.fadeScreen)

    if app.screen == "transition":
        drawImage(app.backgroundImage2,0,
                    0,width = app.width,height = app.height)

        drawImage(app.astronaut2, app.x2, app.y2,
                    height = app.pHeight, width = app.pWidth)
        
        for meteor in app.activeAsteroids:
            drawImage(app.asteroids[app.spriteIndex],
                        meteor['x'], meteor['y'], width = meteor['width'],
                            height = meteor['height'])
        
        for i in range(((app.health-1)//30) + 1):
            drawImage(app.heart, app.hSize + app.hSize * i, 
                        app.hSize, width = app.hSize, height = app.hSize)
        drawRect(0,0,app.width, app.height, 
                    fill = 'black', opacity = app.unFadeScreen)
        
    if app.screen == "gameOver":
        drawImage(app.backgroundImage2,0,
                    0,width = app.width,height = app.height)
        drawImage(app.astronaut2, app.x2, app.y2,
                    height = app.pHeight, width = app.pWidth)
        drawRect(0,0, app.width, app.height,
                    fill = 'red', opacity = 20)
        drawLabel("Game Over", app.cx,
                    app.cy, size = 100, font = "orbitron",
                        bold = True, fill = 'red', border = 'black')
        drawLabel("Press R to Restart", app.cx,
                    app.cy + 100, size = 50, font = "orbitron",
                        bold = True, fill = 'red', border = 'black')

    if app.screen == 'cutscene':
        drawImage(app.backgroundImage2,0,
                    0,width = app.width,height = app.height)
        drawImage(app.csPlanet, app.planetX,
                    app.planetY, width=1000, height=1000) 
        drawImage(app.astronaut2, app.x2,
                    app.y2, height = app.pHeight, width = app.pWidth)

        if app.transitioning == True:
            drawRect(0,0, app.width, app.height,
                        fill = 'black', opacity = app.fadeScreen2)

            

def onMousePress(app, mouseX, mouseY):
    if app.screen == 'menu':
        earthBtnX = app.width * 0.21
        earthBtnY = app.height * 0.75
        if (mouseX > earthBtnX and 
            mouseX < (earthBtnX+ app.width * 0.128125) and
             mouseY > earthBtnY and 
             mouseY < (earthBtnY+app.height*0.0725)):
            app.csPlanet = app.earth
            app.screen = "tutorial"

        saturnBtnX = app.width * 0.64
        saturnBtnY = app.height * 0.75
        if (mouseX > saturnBtnX and 
            mouseX < (saturnBtnX+app.width * 0.128125) and
             mouseY > saturnBtnY and
               mouseY < (saturnBtnY+app.height*0.0725)):
            app.csPlanet = app.saturn
            app.screen = "tutorial"

def onStep(app):
    # if we are in the title screen
    if app.screen == 'menu':
        # Earth bounce
        app.earthY += app.earthDY
        if abs(app.earthY - app.earthBaseY) >= app.floatRange:
            app.earthDY *= -1

        # Saturn bounce
        app.saturnY += app.saturnDY
        if abs(app.saturnY - app.saturnBaseY) >= app.floatRange:
            app.saturnDY *= -1

    elif app.screen == "tutorial":
        app.tutorialTime += 1
        if app.tutorialTime >= 100:
            app.transition = True
        
        app.x2 += app.vx2
        app.y2 += app.vy2
        app.x2 = max(0, min(app.x2, app.width - app.pWidth))
        app.y2 = max(0, min(app.y2, app.height - app.pHeight))

        if app.transition:
            app.fadeScreen += 5
            if app.fadeScreen >= 100:
                app.screen = "transition"

    elif app.screen == 'transition':
        if app.unFadeScreen > 0:
            app.unFadeScreen -= 5

        app.x2 += app.vx
        app.y2 += app.vy
        app.x2 = max(0, min(app.x2, app.width - app.pWidth))
        app.y2 = max(0, min(app.y2, app.height - app.pHeight))


        app.survivalTime += 1
        if app.survivalTime >= 350:
            app.screen = 'cutscene'

        app.spriteIndex += 1
        if app.spriteIndex >= len(app.asteroids):
            app.spriteIndex = 0

        for asteroid in app.activeAsteroids:
            asteroid['x'] -= asteroid['speed']
            if checkCollision(app.x2, app.y2, app.pWidth,
                               app.pHeight, asteroid['x'], asteroid['y'],
                                 asteroid['width'], asteroid['height']):
                app.health -= 30
                if app.health == 0:
                    if app.screen != "gameOver":
                        app.screen = "gameOver"
                        app.sound.pause()
                        app.deathSound.play(loop = False)
                app.activeAsteroids.remove(asteroid)
                break


        app.activeAsteroids = [ a for a in app.activeAsteroids
                                if a['x'] + a['width'] > 0]

        while len(app.activeAsteroids) < 5:
            if len(app.totalAsteroids) == 0:
                for rock in range(20):
                    app.totalAsteroids.append(spawnAsteroids(app))
            
            nextAsteroid = app.totalAsteroids.pop(0)
            if not asteroidOverlapping(app, nextAsteroid['y'],
                                        nextAsteroid['height']):
                app.activeAsteroids.append(nextAsteroid)

    elif app.screen == 'cutscene':
        app.x2+= 10
        if app.planetX > app.width * 0.8:
            app.planetX -= app.planetSpeed
        if app.x2 > app.width:
            app.transitioning = True

    if app.transitioning:
        app.fadeScreen2 += 5
        if app.fadeScreen2 >= 100:
            app.screen = "battle"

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
        app.yB += app.dy

        #checks for player and platform interactions
        nearby = [plat for plat in app.platforms if abs(plat.y - app.yB) < 100] #see Citations for this
        for plat in nearby:
            if plat.isTouching(app.xB, app.yB, app.pWidth, app.pHeight):
                playerBottom = app.yB + app.pHeight
                playerTop = app.yB
                platformTop = plat.y
                platformBottom = plat.y + plat.height
                playerRight = app.xB + app.pWidth
                playerLeft = app.xB
                platLeft = plat.x
                platRight = plat.x + plat.width

                # LANDING on top of platform
                if abs(playerRight - platLeft) < 15:
                    app.xB = plat.x - app.pWidth
                    app.allowedToMove = False

                elif 0 <= (playerBottom - platformTop) <= max(app.dy, 15) and app.dy >= 0:
                    app.yB = plat.y - app.pHeight
                    app.dy = 0
                    app.allowedToMove = True
                    app.xB += plat.speed  # move with platform
                # Hitting right side of platform
                elif abs(platRight - playerLeft) < 15:
                    app.xB = plat.x + plat.width
                    app.allowedToMove = False

                # Hitting head on underside of platform
                elif abs(playerTop - platformBottom) < 15:
                    app.yB = platformBottom
                    app.dy = 0
            app.allowedToMove = True

        #Minion removal when minion dies
        app.minions = [mini for mini in app.minions if mini.health > 0] # See citations 

        #Minion Movement
        for mini in app.minions:
            if mini.plat.move:
                mini.x += mini.plat.speed
            if(mini.playerOnSameY(app.yB + app.pHeight)):
                mini.chasePlayer(app.xB, app.pWidth)
                if (mini.tryAttack(app.xB, app.pWidth) and not app.attack):
                    app.health -= mini.damage  # damage the player
                    app.health = max(app.health, 0)
                    if app.health == 0:
                        if app.screen != "gameOver":
                            app.screen = "gameOver"
                            app.sound.pause()
                            app.deathSound.play(loop = False)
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

def onKeyHold(app, keys):
    if app.screen == "tutorial":
        if "up" in keys and app.y2 >= 0:
            app.arrow = app.arrowImages['up']
            app.vy2 = -app.speed
        if "down" in keys and app.y2 <= 950:
            app.arrow = app.arrowImages['down']
            app.vy2 = app.speed
        if "left" in keys and app.x2 >= 0:
            app.arrow = app.arrowImages['left']
            app.vx2 = -app.speed
        if "right" in keys and app.x2 <= 1800:
            app.arrow = app.arrowImages['right']
            app.vx2 = app.speed
        if len(keys) == 0 and app.arrowD != None:
            app.arrow = app.arrowImages['none']
            app.arrowD = None
    
    if app.screen == "transition":
        if "up" in keys and app.y2 >= 0:
            app.vy = -app.speed
        if "down" in keys and app.y2 <= 950:
            app.vy = app.speed
        if "left" in keys and app.x2 >= 0:
            app.vx = -app.speed
        if "right" in keys and app.x2 <= 1800:
            app.vx = app.speed

def onKeyPress(app, key):
    if app.screen == "gameOver":
        if key == "r":
            if hasattr(app, 'sound'):
                app.sound.pause()
            if hasattr(app, 'deathSound'):
                app.deathSound.pause()
            onAppStart(app)
    

def isTouching(app, x, y, width, height):
    appBottom = app.yB + app.pHeight
    otherbottom = y + height
    appRight = app.xB + app.pWidth
    otherRight = x + width
    if(appBottom >= y and otherbottom >= app.yB and app.xB <= otherRight and x <= appRight):
        return True
    return False

def main():
    screenWidth, screenHeight = getScreenSize()
    runApp(
        width=screenWidth,
       height=screenHeight,
    )
    
if __name__ == '__main__':
    main()



