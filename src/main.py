from cmu_graphics import *
from platform_1 import Platform
import tkinter as tk # Refer to Citation 1 in citations.txt for this line
from PIL import Image
import requests
from io import BytesIO
from urllib.request import urlopen


def loadPilImage(url):
    # Loads a PIL image from a url
    return Image.open(urlopen(url)) 

#background image that I think could be better, do not have to use if you don't like it:
#https://t4.ftcdn.net/jpg/02/43/75/73/360_F_243757367_gBpS6R5c8DB7pL5gw9gi9KXlzFfbdZOA.jpg
imageURLStars = "https://img.freepik.com/free-photo/beautiful-shining-stars-night-sky_181624-622.jpg?t=st=1744994945~exp=1744998545~hmac=5203810e9bf48aca40886feb74c3cff6cf3705e2890406eb59b83cc3f90c2819&w=1380"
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
#Refer to Citations 1 in citations.txt for this code

#****************************************************************** Main Drawing Code 
def onAppStart(app):
    #Variables to keep track of which screen is activated
    app.titleScreen = False
    app.saturnBattleScreen = True
    app.earthBattleScreen = False
    app.travelScreen = False

    #Rectangle Size
    app.cx = app.width/2
    app.cy = app.height/2
    app.length = app.width - app.width/10
    app.tall = app.height - app.height/3
    app.floatRange = 20
    app.stepsPerSecond = 1000

    #Background Image
    pil = loadPilImage("https://img.freepik.com/free-photo/beautiful-shining-stars-night-sky_181624-622.jpg?t=st=1744994945~exp=1744998545~hmac=5203810e9bf48aca40886feb74c3cff6cf3705e2890406eb59b83cc3f90c2819&w=1380")
    app.imgW, app.imgH = pil.size
    
    #app.earthUrl =
    pil = loadPilImage("https://img.freepik.com/free-psd/detailed-3d-model-earth-transparent-background_84443-29384.jpg?ga=GA1.1.1725902660.1744996116&semt=ais_hybrid&w=740")
    app.earthX, app.earthY = 220,200
    app.earthDY = 2
    app.earthBaseY = app.earthY
    
    #app.saturnURL =
    pil = loadPilImage("https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/stunning-3d-render-ringed-planet-celestial-body-cosmic-wonder_191095-79308-removebg-preview.png")
    app.saturnX, app.saturnY = 1000, 200
    app.saturnDY = 3.5
    app.saturnBaseY = app.saturnY


def redrawAll(app):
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
        drawImage(imageURLStars, 175, 100)







def onMousePress(app, mouseX, mouseY):
    if distance(mouseX,mouseY,app.width/2, app.height/2) < app.width/10:
        pass

def onStep(app):
    app.earthY += app.earthDY
    if abs(app.earthY - app.earthBaseY) > app.floatRange:
        app.earthDY *= -1

    # Saturn bounce
    app.saturnY += app.saturnDY
    if abs(app.saturnY - app.saturnBaseY) > app.floatRange:
        app.saturnDY *= -1
runApp(width=screenWidth, height=screenHeight)

