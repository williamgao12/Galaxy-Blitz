from cmu_graphics import *
<<<<<<< HEAD
from platform_1 import Platform
from Conversion import conversion
import tkinter as tk # Refer to Citation 1 in citations.txt for this line
=======
import tkinter as tk
>>>>>>> 83403ab27734f2933f9fcc7bf0eed67b7acec6b2
from PIL import Image
import requests
from io import BytesIO
from urllib.request import urlopen


def loadPilImage(url):
    # Loads a PIL image from a url
    return Image.open(urlopen(url)) 

imageURL = "https://img.freepik.com/free-photo/beautiful-shining-stars-night-sky_181624-622.jpg?t=st=1744994945~exp=1744998545~hmac=5203810e9bf48aca40886feb74c3cff6cf3705e2890406eb59b83cc3f90c2819&w=1380"
imageURLEarth = "https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/earth-ball-planet-isolated_23-2151806117-removebg-preview.png"
imageURLSaturn = "https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/stunning-3d-render-ringed-planet-celestial-body-cosmic-wonder_191095-79308-removebg-preview.png"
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


#****************************************************************** Main Drawing Code 
def onAppStart(app):
<<<<<<< HEAD
    #Variables to keep track of which screen is activated
    app.titleScreen = True
    app.saturnBattleScreen = False
    app.earthBattleScreen = False
    app.travelScreen = False

    #Platform List for battle sequence
    #Note that the parameters are (does it move?, fraction of screen x
    #fraction of screen y, fraction of screen width, fraction of screen height)
    #therefore each parameter should be between 1-100
    app.platforms = [Platform(False, 90, 90, 10, 10, 10), 
                     Platform(False, 0, 10, 10, 10, 10),]

=======
>>>>>>> 83403ab27734f2933f9fcc7bf0eed67b7acec6b2
    #Rectangle Size

    app.cx = app.width/2
    app.cy = app.height/2

    app.rectWidth = app.width * 0.83
    app.rectHeight = app.height*0.90
    app.buttonW = app.height * 0.15
    app.buttonH = app.height * 0.1
    app.floatRange = 15
    app.stepsPerSecond = 2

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

def redrawAll(app):
<<<<<<< HEAD
    if(app.titleScreen):
        #title screen being activated
        drawImage(imageURLStars, 175,100)
        #likePill = loadPill(app.EarthUrl)
        
        drawRect(175, 100, 1380, 920, fill = None, border = 'gray', borderWidth = 50)

        drawRect(350, 750, 200, 100, fill = 'gray')
        drawLabel("Press for Earth",450, 800, size = 25)

        drawRect(1180, 740, 200, 100, fill = 'gray')
        drawLabel("Press for Saturn",1280, 790,size = 25)

        drawLabel(" Space Game", app.width/2, 120, fill = 'blue', size = 30, border = 'black')

        drawImage(imageURLEarth, app.earthX, app.earthY)

        drawImage(imageURLSaturn, app.saturnX, app.saturnY )
    elif(app.saturnBattleScreen):
        #saturn battle sequence screen activated
        drawImage(imageURLStars, 0, 0)
        print(app.height, app.width)
        #drawingPlatforms
        for plat in app.platforms:
            drawRect(plat.x, plat.y, plat.width, plat.height, fill = "green")

=======
    drawImage(imageURL, 175,90)
    #likePill = loadPill(app.EarthUrl)
    
    drawRect(app.cx,app.cy, app.rectWidth, app.rectHeight, fill = None, border = 'gray', borderWidth = 65, align = 'center')
>>>>>>> 83403ab27734f2933f9fcc7bf0eed67b7acec6b2

    earthBtnX = app.width * 0.21
    earthBtnY = app.height * 0.75
    drawRect(earthBtnX, earthBtnY, 200,100, fill = 'gray')
    earthLabelX = app.width * 0.27
    earthLabelY = app.height * 0.8
    drawLabel("Press for Earth",earthLabelX, earthLabelY, size = 25)

    saturnBtnX = app.width * 0.69
    saturnBtnY = app.height * 0.75
    drawRect(saturnBtnX, saturnBtnY, 200,100, fill = 'gray')
    saturnLabelX = app.width * 0.75
    saturnLabelY = app.height * 0.8
    drawLabel("Press for Saturn",saturnLabelX, saturnLabelY,size = 25)

    drawLabel(" Space Game", app.cx , app.height * 0.075, fill = 'blue', size = 30, border = 'black')

    drawImage(imageURLEarth, app.earthX, app.earthY)

    drawImage(imageURLSaturn, app.saturnX, app.saturnY )


def onMousePress(app, mouseX, mouseY):
    earthBtnX = app.width * 0.21
    earthBtnY = app.height * 0.75
    if (mouseX > earthBtnX and mouseX < (earthBtnX+ 200) and mouseY > earthBtnY and mouseY < (earthBtnY+100)):
        pass

    saturnBtnX = app.width * 0.69
    saturnBtnY = app.height * 0.75
    if (mouseX > saturnBtnX and mouseX < (saturnBtnX+200) and mouseY > saturnBtnY and mouseY < (saturnBtnY+100)):
        pass

def onStep(app):
    # if we are in the title screen
    if(app.titleScreen):
        # Earth bounce
        app.earthY += app.earthDY
        if abs(app.earthY - app.earthBaseY) > app.floatRange:
            app.earthDY *= -1

        # Saturn bounce
        app.saturnY += app.saturnDY
        if abs(app.saturnY - app.saturnBaseY) > app.floatRange:
            app.saturnDY *= -1
    
    #Moving Platforms
    for plat in app.platforms:
        if(plat.move):
            plat.movePlatform()

runApp(width=screenWidth, height=screenHeight)

