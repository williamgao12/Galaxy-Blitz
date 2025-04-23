from cmu_graphics import *
from urllib.request import urlopen
import tkinter as tk
from PIL import Image
import json
import random

# ----------------- MEMORY SYSTEM -----------------
MEMORY_FILE = "playerProfile.json"
defaultProfile = {
    "meleeUsed": 0,
    "deathCount": 0
}

def saveProfile(profile):
    with open(MEMORY_FILE, 'w') as f:
        json.dump(profile, f)

def loadProfile():
    try:
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return defaultProfile.copy()

# ----------------- IMAGE LOADING -----------------
def loadPilImage(url):
    return Image.open(urlopen(url))

imageURL = "https://t4.ftcdn.net/jpg/02/43/75/73/360_F_243757367_gBpS6R5c8DB7pL5gw9gi9KXlzFfbdZOA.jpg"

root = tk.Tk()
screenWidth = root.winfo_screenwidth()
screenHeight = root.winfo_screenheight()
root.destroy()

# ----------------- MAIN APP -----------------
def onAppStart(app):
    pil = loadPilImage(imageURL)
    app.backgroundImage = CMUImage(pil)
    app.profile = loadProfile()
    app.meleeUsed = 0
    app.bossBlockChance = 0.1

    if app.profile["meleeUsed"] > 30:
        app.bossBlockChance += 0.3

    app.health = 100
    app.stepsPerSecond = 50

# ----------------- BOSS DEFENSE -----------------
def bossDefends(app):
    return random.random() < app.bossBlockChance

# ----------------- DRAW -----------------
def redrawAll(app):
    drawImage(app.backgroundImage, 0, 0, width=screenWidth, height=screenHeight)
    drawLabel(f"Health: {app.health}", 20, 20, size=20, fill='white')
    drawLabel(f"Melee Used This Run: {app.meleeUsed}", 20, 50, size=20, fill='white')

# ----------------- INPUT HANDLING -----------------
def onKeyPress(app, key):
    if key == "space":
        app.meleeUsed += 1
        if bossDefends(app):
            print("Boss blocked your attack!")
        else:
            print("Your melee hit the boss!")
            app.health -= 10

# ----------------- PLAYER DEATH -----------------
def checkPlayerDeath(app):
    if app.health <= 0:
        print("Player died. Saving profile...")
        app.profile["meleeUsed"] += app.meleeUsed
        app.profile["deathCount"] += 1
        saveProfile(app.profile)
        app.health = 100
        app.meleeUsed = 0

# ----------------- GAME LOOP -----------------
def onStep(app):
    checkPlayerDeath(app)

runApp(width=screenWidth, height=screenHeight)
