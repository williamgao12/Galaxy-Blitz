from cmu_graphics import *
import tkinter as tk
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
    #Rectangle Size

    app.cx = app.width/2
    app.cy = app.height/2

    app.rectWidth = app.width * 0.81
    app.rectHeight = app.height*0.88
    app.buttonW = app.height * 0.15
    app.buttonH = app.height * 0.1
    app.floatRange = 15
    app.stepsPerSecond = 2

    #Background Image
    pil = loadPilImage("https://img.freepik.com/free-photo/beautiful-shining-stars-night-sky_181624-622.jpg?t=st=1744994945~exp=1744998545~hmac=5203810e9bf48aca40886feb74c3cff6cf3705e2890406eb59b83cc3f90c2819&w=1380")
    app.imgW, app.imgH = pil.size
    
    #app.earthUrl =
    pil = loadPilImage("https://img.freepik.com/free-psd/detailed-3d-model-earth-transparent-background_84443-29384.jpg?ga=GA1.1.1725902660.1744996116&semt=ais_hybrid&w=740")
    app.earthX, app.earthY = app.width * 0.15, app.height * 0.2
    app.earthDY = 2
    app.earthBaseY = app.earthY
    
    #app.saturnURL =
    pil = loadPilImage("https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/stunning-3d-render-ringed-planet-celestial-body-cosmic-wonder_191095-79308-removebg-preview.png")
    app.saturnX, app.saturnY = app.width * 0.55, app.height * 0.2
    app.saturnDY = 3.5
    app.saturnBaseY = app.saturnY

def redrawAll(app):
    drawImage(imageURL, 175,90)
    #likePill = loadPill(app.EarthUrl)
    
    drawRect(app.cx,app.cy, app.rectWidth, app.rectHeight, fill = None, border = 'gray', borderWidth = 15, align = 'center')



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

