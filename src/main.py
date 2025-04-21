from cmu_graphics import *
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
    
    if app.screen == 'menu':
        drawImage(imageURL, app.width*0.09,app.height*0.06)
        #likePill = loadPill(app.EarthUrl)
        
        drawRect(app.cx,app.cy, app.rectWidth, app.rectHeight, fill = None, border = 'gray', borderWidth = 65, align = 'center')

        earthBtnX = app.width * 0.21
        earthBtnY = app.height * 0.75
        drawRect(earthBtnX, earthBtnY, app.width * 0.125,app.height*0.0725, fill = 'gray')
        earthLabelX = app.width * 0.27
        earthLabelY = app.height * 0.77
        drawLabel("Press for Earth",earthLabelX, earthLabelY, size = 25)

        saturnBtnX = app.width * 0.64
        saturnBtnY = app.height * 0.75
        drawRect(saturnBtnX, saturnBtnY, app.width * 0.126,app.height*0.0725, fill = 'gray')
        saturnLabelX = app.width * 0.7
        saturnLabelY = app.height * 0.77
        drawLabel("Press for Saturn",saturnLabelX, saturnLabelY,size = 25)

        drawLabel(" Space Game", app.cx , app.height * 0.075, fill = 'blue', size = 30, border = 'black')

        drawImage(imageURLEarth, app.earthX, app.earthY)

        drawImage(imageURLSaturn, app.saturnX, app.saturnY )

    if app.screen == "transition":
        drawImage(imageURL,app.width*0.09,app.height*0.06)
    #likePill = loadPill(app.EarthUrl)
    
        drawRect(app.cx,app.cy, app.rectWidth, app.rectHeight, fill = None, border = 'gray', borderWidth = 20, align = 'center')
=======
    #drawImage(imageURL, app.width*0.09,app.height*0.06)
    #likePill = loadPill(app.EarthUrl)
    
    drawRect(app.cx,app.cy, app.rectWidth, app.rectHeight, fill = None, border = 'gray', borderWidth = 65, align = 'center')

    earthBtnX = app.width * 0.21
    earthBtnY = app.height * 0.75
    drawRect(earthBtnX, earthBtnY, app.width * 0.125,app.height*0.0725, fill = 'gray')
    earthLabelX = app.width * 0.27
    earthLabelY = app.height * 0.77
    drawLabel("Press for Earth",earthLabelX, earthLabelY, size = 25)

    saturnBtnX = app.width * 0.64
    saturnBtnY = app.height * 0.75
    drawRect(saturnBtnX, saturnBtnY, app.width * 0.126,app.height*0.0725, fill = 'gray')
    saturnLabelX = app.width * 0.7
    saturnLabelY = app.height * 0.77
    drawLabel("Press for Saturn",saturnLabelX, saturnLabelY,size = 25)

    drawLabel(" Space Game", app.cx , app.height * 0.075, fill = 'blue', size = 30, border = 'black')

    #drawImage(imageURLEarth, app.earthX, app.earthY)

    #drawImage(imageURLSaturn, app.saturnX, app.saturnY )


>>>>>>> 858b712e4af2aa95dfec9c70e5387ca1cef77a26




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
        if abs(app.earthY - app.earthBaseY) > app.floatRange:
            app.earthDY *= -1

        # Saturn bounce
        app.saturnY += app.saturnDY
        if abs(app.saturnY - app.saturnBaseY) > app.floatRange:
            app.saturnDY *= -1

runApp(
       width=screenWidth,
       height=screenHeight)



