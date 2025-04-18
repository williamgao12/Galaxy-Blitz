from cmu_graphics import *
import tkinter as tk
from PIL import Image
import requests
from io import BytesIO
from urllib.request import urlopen


def loadPilImage(url):
    # Loads a PIL image from a url
    return Image.open(urlopen(url)) 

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

# Image
image_url = "https://img.freepik.com/premium-photo/stars-galaxy-outer-space-sky-night-universe-black-starry-background-shiny-starfield_146539-135.jpg?semt=ais_hybrid&w=740"
response = requests.get(image_url)
image = Image.open(BytesIO(response.content))


#****************************************************************** Main Drawing Code 
def onAppStart(app):
    pass
    #app.saturnUrl =
def redrawAll(app):
    drawRect(app.width/2, app.height/2, app.width - app.width/10, app.height - app.height/3, fill = image.show(), border = 'black', align= 'center')
    #likePill = loadPill(app.EarthUrl)

def onMousePress(app, mouseX, mouseY):
    if distance(mouseX,mouseY,app.width/2, app.height/2) < app.width/10:
        app.saturnUrl = "https://cdn.pixabay.com/photo/2013/07/12/16/00/saturn-73324_960_720.png"
        app.earthUrl = "https://cdn.pixabay.com/photo/2013/07/12/16/00/saturn-73324_960_720.png"
        app.moonUrl = "https://cdn.pixabay.com/photo/2013/07/12/16/00/saturn-73324_960_720.png"
        app.marsUrl = "https://cdn.pixabay.com/photo/2013/07/12/16/00/saturn-73324_960_720.png"
        app.venusUrl = "https://cdn.pixabay.com/photo/2013/07/12/16/00/saturn-73324_960_720.png"
        app.mercuryUrl = "https://cdn.pixabay.com/photo/2013/07/12/16/00/saturn-73324_960_720.png"
        app.jupiterUrl = "https://cdn.pixabay.com/photo/2013/07/12/16/00/saturn-73324_960_720.png"
        app.neptuneUrl = "https://cdn.pixabay.com/photo/2013/07/12/16/00/saturn-73324_960_720.png"
        app.uranusUrl = "https://cdn.pixabay.com/photo/2013/07/12/16/00/saturn-73324_960_720.png"
runApp(width=screenWidth, height=screenHeight)

