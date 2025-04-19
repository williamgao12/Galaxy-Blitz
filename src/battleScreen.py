from cmu_graphics import *
from platform_1 import Platform
from Conversion import conversion
import tkinter as tk # Refer to Citation 1 in citations.txt for this line
from PIL import Image
import requests
from io import BytesIO
from urllib.request import urlopen


def loadPilImage(url):
    # Loads a PIL image from a url
    return Image.open(urlopen(url)) 

imageURL = "https://img.freepik.com/free-photo/beautiful-shining-stars-night-sky_181624-622.jpg?t=st=1744994945~exp=1744998545~hmac=5203810e9bf48aca40886feb74c3cff6cf3705e2890406eb59b83cc3f90c2819&w=1380"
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
    pil = loadPilImage("https://raw.githubusercontent.com/Dexpressoo/Charles-Hu---15-112-TP/refs/heads/main/wmremove-transformed.jpeg")
    app.imgW, app.imgH = pil.size

    #Platforms
    app.platforms = [Platform(True, 31, 20, 20, 5, 30, 70, 20,"lightSalmon"), 
                     Platform(True, 21, 40, 20, 5, 20, 70, 20,"lightSalmon"),
                     Platform(False, 70, 75, 20, 5, 0, 0, 0, "lightSalmon"),
                     Platform(False, 0, 93, 100, 7, 0, 0, 0, "coral")]
    
    #move, x, y, width, height, left, right, speed
    app.stepsPerSecond = 5000

def redrawAll(app):
    drawImage(imageURL, 0, 0)
    for plat in app.platforms:
        drawRect(plat.x, plat.y, plat.width, plat.height, fill = plat.color)



def onMousePress(app, mouseX, mouseY):
    pass

def onStep(app):
    for plat in app.platforms:
        if(plat.move):
            plat.movePlatform()
            if(plat.x <= plat.left or plat.x + plat.width >= plat.right):
                plat.changeDirection()
            
        

    

runApp(width=screenWidth, height=screenHeight)

