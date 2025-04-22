from cmu_graphics import *
import random
import tkinter as tk # Refer to Citation 1 in citations.txt for this line
from PIL import Image
import requests
from io import BytesIO
from urllib.request import urlopen


def loadPilImage(url):
    # Loads a PIL image from a url
    return Image.open(urlopen(url)) 

imageURL = "https://github.com/Dexpressoo/Charles-Hu---15-112-TP/blob/main/STScI-01EVVCR6Q459TC4BT6G5SB0H3W%20(2).jpg?raw=true"
imageURLEarth = "https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/earth-ball-planet-isolated_23-2151806117-removebg-preview.png"
imageURLSaturn = "https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/stunning-3d-render-ringed-planet-celestial-body-cosmic-wonder_191095-79308-removebg-preview.png"
# Distance
def distance(x0, y0, x1, y1):
    return ((x1-x0)**2 + (y1-y0)**2) ** 0.5

#*****************************************************************       Title Screen        ************************************************************************************************
#********************************************************************************************************************************************************************************************
#*******************************************************************************************************************************************************************************************

def conversion(percentage, fullValue):
    return (percentage/100) * fullValue

# makes app the size of the screen
root = tk.Tk()
screenWidth = root.winfo_screenwidth()
screenHeight = root.winfo_screenheight()
root.destroy()
root = tk.Tk()
    

#****************************************************************** Main Drawing Code 
def onAppStart(app):

    #Menu Screen
    app.screen = 'menu'

    app.activeAsteroids = []

    #sound
    file = 'space_music.mp3'
    app.sound = Sound(file)
    app.sound.play(loop = True)

    #images
    pil = loadPilImage(imageURL)
    pil2 = loadPilImage(imageURLEarth)
    pil3 = loadPilImage(imageURLSaturn)
    app.backgroundImage = CMUImage(pil)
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
    pil = loadPilImage("https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/wmremove-transformed.jpeg")
    app.imgW, app.imgH = pil.size
    
    #app.earthUrl =
    pil = loadPilImage("https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/wmremove-transformed.jpeg")
    app.earthX, app.earthY = app.width * 0.15, app.height * 0.2
    app.earthDY = 2
    app.earthBaseY = app.earthY
    
    #app.saturnURL =
    pil = loadPilImage("https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/stunning-3d-render-ringed-planet-celestial-body-cosmic-wonder_191095-79308-removebg-preview.png")
    app.saturnX, app.saturnY = app.width * 0.55, app.height * 0.2
    app.saturnDY = 3.5
    app.saturnBaseY = app.saturnY


# TRANSITION SCREEN
    app.astronaut2 = "src/astronaut_spaceship.png"
    app.astronaut = "src/astronaut.png"

    app.pWidth = conversion(5, screenWidth)
    app.pHeight = conversion(6.5, screenWidth)
    app.y = conversion(88, screenHeight)
    app.y2 = conversion(50, screenHeight)
    app.x = conversion(47, screenWidth)
    app.x2 = conversion(10,screenWidth)
    
    #Hearts
    app.hSize = conversion(3, screenWidth)
    app.health = 100
    app.heart = CMUImage(Image.open("src/heart_80x80_transparent.png"))

    app.asteroids = ["src/Asteroid1.png",
                    "src/Asteroid2.png",
                    "src/Asteroid3.png",
                    "src/Asteroid4.png",
                    "src/Asteroid5.png",
                    "src/Asteroid6.png",
                    "src/Asteroid7.png",
                    "src/Asteroid8.png",
                    "src/Asteroid9.png",
                    "src/Asteroid10.png"]
    app.totalAsteroids = []

    for rock in range(20):
        width = random.randint(100,300)
        height = random.randint(100,300)
        y = random.randint(0,app.height - height)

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
        app.totalAsteroids.append(asteroid)

    
    app.spriteIndex = 0

def asteroidOverlapping(app, newY, newHeight):
    for asteroid in app.activeAsteroids:
        ay = asteroid['y']
        ah = asteroid['height']
        if (newY < ay + ah) and (newY + newHeight > ay):
            return True
    return False

def getHeartsLeft(app):
    100 // app.hearts

def checkCollision(x1, y1, w1, h1, x2, y2, w2 ,h2):
    return (x1 < x2 + w2 and x1 + w1 > x2 and y1 < y2 + h2 and y1 + h1 > y2)

def redrawAll(app):
    
    if app.screen == 'menu':
        drawImage(app.backgroundImage,0,0, width = app.width, height = app.height)
        #likePill = loadPill(app.EarthUrl)
        
        drawRect(0,0, app.width, app.height, fill = None, border = 'gray', borderWidth = 65)

        earthBtnX = app.width * 0.21
        earthBtnY = app.height * 0.75
        drawRect(earthBtnX, earthBtnY, app.width * 0.125,app.height*0.0725, fill = 'gray')
        earthLabelX = app.width * 0.27
        earthLabelY = app.height * 0.79
        drawLabel("Press for Earth",earthLabelX, earthLabelY, size = 25, font = "orbitron", bold = True)

        saturnBtnX = app.width * 0.64
        saturnBtnY = app.height * 0.75
        drawRect(saturnBtnX, saturnBtnY, app.width * 0.126,app.height*0.0725, fill = 'gray')
        saturnLabelX = app.width * 0.7
        saturnLabelY = app.height * 0.79
        drawLabel("Press for Saturn",saturnLabelX, saturnLabelY,size = 25, font = "orbitron", bold = True)

        drawLabel(" Space Game", app.cx , app.height * 0.03, fill = 'blue', size = 40, border = 'black', borderWidth = 2, font = "orbitron")

        drawImage(app.earth, app.earthX, app.earthY)

        drawImage(app.saturn, app.saturnX, app.saturnY)

        drawImage(app.astronaut, app.x, app.y, height = app.pHeight, width = app.pWidth)

    if app.screen == "transition":
        drawImage(app.backgroundImage,0,0,width = app.width,height = app.height)
    #likePill = loadPill(app.EarthUrl)
    
        drawImage(app.astronaut2, app.x2, app.y2, height = app.pHeight, width = app.pWidth)
        
        for meteor in app.activeAsteroids:
            drawImage(app.asteroids[app.spriteIndex], meteor['x'], meteor['y'], width = meteor['width'], height = meteor['height'])
        
        for i in range(((app.health-1)//20) + 1):
            drawImage(app.heart, app.hSize + app.hSize * i, app.hSize, width = app.hSize, height = app.hSize)



def onMousePress(app, mouseX, mouseY):
    if app.screen == 'menu':
        earthBtnX = app.width * 0.21
        earthBtnY = app.height * 0.75
        if (mouseX > earthBtnX and mouseX < (earthBtnX+ app.width * 0.128125) and mouseY > earthBtnY and mouseY < (earthBtnY+app.height*0.0725)):
            app.screen = "transition"

        saturnBtnX = app.width * 0.64
        saturnBtnY = app.height * 0.75
        if (mouseX > saturnBtnX and mouseX < (saturnBtnX+app.width * 0.128125) and mouseY > saturnBtnY and mouseY < (saturnBtnY+app.height*0.0725)):
            app.screen = "transition"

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
    if app.screen == 'transition':
        app.spriteIndex += 1
        if app.spriteIndex >= len(app.asteroids):
            app.spriteIndex = 0

        for asteroid in app.activeAsteroids:
            asteroid['x'] -= asteroid['speed']
            if checkCollision(app.x2, app.y2, app.pWidth, app.pHeight, asteroid['x'], asteroid['y'], asteroid['width'], asteroid['height']):
                app.health -= 20
                if app.health < 0:
                    app.health = 0
                app.activeAsteroids.remove(asteroid)
                break


        app.activeAsteroids = [ a for a in app.activeAsteroids if a['x'] + a['width'] > 0]

        while len(app.activeAsteroids) < 20 and len(app.totalAsteroids) > 0:

            nextAsteroid = app.totalAsteroids.pop(0)

            if not asteroidOverlapping(app, nextAsteroid['y'], nextAsteroid['height']):
                app.activeAsteroids.append(nextAsteroid)

def onKeyHold(app, keys):
    if app.screen == "transition":
        if "up" in keys and app.y2 >= 0:
            app.y2 -= 30
        elif "down" in keys and app.y2 <= 950:
            app.y2 += 30

runApp(
       width=screenWidth,
       height=screenHeight)



