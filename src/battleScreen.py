from cmu_graphics import *
from urllib.request import urlopen
from platform_1 import Platform
from Conversion import conversion
from minions_1 import Minions_1
import tkinter as tk # Refer to Citation 1 in citations.txt for this line
from PIL import Image
from boss_1 import Boss_1
from ai import bossDefends


def loadPilImage(url):
    # Loads a PIL image from a url
    return Image.open(urlopen(url)) 
# Distance
def distance(x0, y0, x1, y1):
    return ((x1-x0)**2 + (y1-y0)**2) ** 0.5

# makes app the size of the screen
#Refer to Citation 1 in citations.txt for this block of code above
def initalize():
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    screenWidth = root.winfo_screenwidth()
    screenHeight = root.winfo_screenheight()
    root.destroy()
    return screenWidth, screenHeight

#************************************** Main Drawing Code 
def onAppStart(app):
    #creates all the sprites
    initalizeSprites(app)
    initalizePlayerProperties(app)
    initalizeGameProperties(app)


def initalizeGameProperties(app):
    app.keyPressed = False
    app.hSize = conversion(3, app.width)
    app.bossSequence = False
    app.bossFightPhase = False
    app.flagHeight = conversion(7, app.width)
    app.flagWidth = conversion(5, app.width)
    app.flagX = app.platforms[-1].x + app.platforms[-1].width/2
    app.flagY = app.platforms[-1].y - app.flagHeight
    app.bossSpawned = False
    app.stepsPerSecond = 50
    app.count = 0
def initalizePlayerProperties(app):
    app.spriteIndexB = 0
    app.By = conversion(70, app.height)
    app.Bx = conversion(10, app.width)
    app.Bdx = 0
    app.Bdy = 1
    app.direc = "right"
    app.gravity = 0.4
    app.pBWidth = conversion(4, app.width)
    app.pBHeight = conversion(5, app.width)
    app.health = 100
    app.damage = 40
    app.allowedToMove = True
    app.attack = False
    app.cooldown = 50
    app.allowAttack = True

def initalizeSprites(app): #refer to Citations for sprite Information
    imageURLB = ("https://t4.ftcdn.net/jpg/02/43/75/73/360_F_243757367_gB"
    "pS6R5c8DB7pL5gw9gi9KXlzFfbdZOA.jpg")
    app.backgroundImageB = CMUImage(loadPilImage(imageURLB))
    app.heart = CMUImage(Image.open("src/heart_80x80_transparent.png"))
    #Platforms
    app.platforms = [Platform(False, 0, 93, 100, 7, 0, 0, 0, "coral"),
                     Platform(True, 5, 55, 20, 3, 0, 35, 5,"lightSalmon"), 
                     Platform(True, 40, 65, 20, 3, 40, 70, 5,"lightSalmon"),
                     Platform(False, 75, 80, 30, 3, 0, 0, 0, "lightSalmon"),
                     Platform(True, 35, 40, 30, 3, 30, 80, 5, "lightSalmon"),
                     Platform(False, 80, 25, 20, 3, 0, 0, 0, "lightSalmon")]

    #move, x, y, width, height, left, right, speed, color

    app.minions = [Minions_1(15, 100, app.platforms[1]),
                   Minions_1(10, 80, app.platforms[2]),
                   Minions_1(10, 100, app.platforms[3]),
                   Minions_1(10, 100, app.platforms[3]),
                   Minions_1(15, 120, app.platforms[4])]
    #damage, health, plat

    app.minionSprite = [CMUImage(Image.open("src/Skeleton_Frame1.png")),
                        CMUImage(Image.open("src/Skeleton_Frame2.png")),
                        CMUImage(Image.open("src/Skeleton_Frame1_M.png")),
                        CMUImage(Image.open("src/Skeleton_Frame2_M.png")),
                        CMUImage(Image.open("src/skeleton_idle.png")),
                        CMUImage(Image.open("src/skeleton_attack2.png")),
                        CMUImage(Image.open("src/skeleton_idle_mirrored.png")),
                    CMUImage(Image.open("src/skeleton_attack2_mirrored.png"))]
    app.astronauts = [CMUImage(Image.open("src/astronaut1.png")), 
                      CMUImage(Image.open("src/astronaut2.png")), 
                      CMUImage(Image.open("src/astronaut1_mirrored.png")),
                      CMUImage(Image.open("src/astronaut2_mirrored.png")),
                      CMUImage(Image.open("src/thrust1.png")),
                      CMUImage(Image.open("src/thrust1_mirrored.png"))]

    
    # app.explosion = [CMUImage(Image.open("src/explosion_frame_1.png")),
    #                  CMUImage(Image.open("src/explosion_frame_2.png")),
    #                  CMUImage(Image.open("src/explosion_frame_3.png")),
    #                  CMUImage(Image.open("src/explosion_frame_4.png"))]

    app.flag = CMUImage(Image.open("src/flag.png"))
    

    
def redrawAll(app):

    #drawBackground
    drawImage(app.backgroundImageB, 0, 0, 
              width = app.width, height = app.height)
    #drawPlatforms
    for plat in app.platforms:
        drawRect(plat.x, plat.y, plat.width, plat.height, fill = plat.color)
    #drawMinions
    drawImage(app.astronauts[app.spriteIndexB], app.Bx, 
              app.By, height = app.pBHeight, width = app.pBWidth)
    for mini in app.minions:
        drawImage(app.minionSprite[mini.spriteIndex], mini.x, 
                  mini.y, height = mini.height, width = mini.width)
        drawRect(mini.x , mini.y, max(1, mini.health//2),
                 conversion(0.5, app.height), fill = "green")
    #drawHearts
    for i in range(((app.health-1)//20) + 1):
        drawImage(app.heart, app.hSize + app.hSize * i,
                   app.hSize *3, width = app.hSize, height = app.hSize)
    drawLabel("Health", app.hSize * 3.5, app.hSize * 2.5, size=20, fill="white")
    #drawCooldownBar
    drawLabel("Cooldown", app.hSize * 7 + (5 * app.hSize) / 2,
               app.hSize * 2.5, size=20, fill="white")
    drawRect(app.hSize * 7, app.hSize * 3, 
             int(5 * app.hSize * app.cooldown // 50+ 1), app.hSize, fill="red")
    drawRect(app.hSize *7, app.hSize *3, 50 * app.hSize/10, 
             app.hSize, fill = None, border = "white")
    #drawFlag
    if(not app.bossFightPhase):
        drawImage(app.flag, app.flagX - app.flagWidth/2, 
                  app.flagY, width = app.flagWidth,height = app.flagHeight)


def onKeyHold(app, key):
    app.keyPressed = True
    if(app.allowedToMove):
        if("left" in key):
            app.Bx -=7
            app.direc = "left"
        if("right" in key):
            app.Bx +=7
            app.direc = "right"

def onKeyPress(app, key):
    if("up" in key):
        for plat in app.platforms:
            playerBottom = app.By + app.pBHeight
            platformTop = plat.y

            # Check if touching platform and standing on top
            if (plat.isTouching(app.Bx, app.By,
                                    app.pBWidth, app.pBHeight)):
                if (abs(playerBottom - platformTop) <= 10 
                    and app.Bdy == 0):
                    app.Bdy = -15
    if("space" in key):
        if(not app.bossSequence):
            nearbyMinions = [mini for mini in 
                             app.minions if 
                             abs(mini.y - app.By) < 100] #check Citations
        else:
            nearbyMinions = [app.boss]
        #attacking
        if(app.allowAttack):
            app.attack = True
            if(app.direc == "left"):
                app.spriteIndexB = 5
                app.Bx -= conversion(6, app.width)
            elif(app.direc == "right"):
                app.spriteIndexB = 4
            if(app.spriteIndexB == 4 or app.spriteIndexB == 5):
                app.pBWidth = conversion(10, app.width)
            for mini in nearbyMinions:
                if not mini.isTouching(app.Bx, app.By, app.pBWidth, app.pBHeight):
                    continue
                if mini is app.boss:
                    # bossDefends comes from your AI module
                    if bossDefends(app):
                        print("Boss blocks your swing!")
                    else:
                        mini.health -= app.damage
                else:
                    mini.health -= app.damage
            app.cooldown = 50
            
def onKeyRelease(app, key):
    app.keyPressed = False
    if app.attack and app.spriteIndexB == 5:
        app.Bx += conversion(6, app.width)
    app.attack = False
    app.pBWidth = conversion(4, app.width)
    
def onStep(app):
    app.count +=1 

    #checks if player reached flag
    if(isTouching(app, app.flagX, app.flagY, 
                  app.flagWidth, app.flagHeight)):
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
    updateAttackAnimation(app)

    #checks for player and platform interactions
    checkPlayerandPlatform(app)

    #Minion removal when minion dies
    app.minions = [mini for mini in 
                   app.minions if mini.health > 0] # See citations 

    #Minion Movement
    updateMinionAnimation(app)
    #updateBoss Screen
    updateBossAI(app)
    if app.bossFightPhase and not app.bossSpawned:
        if app.bossFightPhase and app.bossSpawned:
            updateBossAI(app)
        updateBossScreen(app)

def checkPlayerandPlatform(app):
    nearby = [plat for plat in app.platforms 
              if abs(plat.y - app.By) < 100] #see Citations for this
    for plat in nearby:
        if plat.isTouching(app.Bx, app.By, app.pBWidth, app.pBHeight):
            playerBottom = app.By + app.pBHeight
            playerTop = app.By
            platformTop = plat.y
            platformBottom = plat.y + plat.height
            playerRight = app.Bx + app.pBWidth
            playerLeft = app.Bx
            platLeft = plat.x
            platRight = plat.x + plat.width

            # LANDING on top of platform
            if abs(playerRight - platLeft) < 15:
                app.Bx = plat.x - app.pBWidth
                app.allowedToMove = False

            elif (0 <= (playerBottom - platformTop) 
                  <= max(app.Bdy, 15) and app.Bdy >= 0):
                app.By = plat.y - app.pBHeight
                app.Bdy = 0
                app.allowedToMove = True
                app.Bx += plat.speed  # move with platform
            # Hitting right side of platform
            elif abs(platRight - playerLeft) < 15:
                app.Bx = plat.x + plat.width
                app.allowedToMove = False

            # Hitting head on underside of platform
            elif abs(playerTop - platformBottom) < 15:
                app.By = platformBottom
                app.Bdy = 0
        app.allowedToMove = True

def updateMinionAnimation(app):
    for mini in app.minions:
        if mini.plat.move:
            mini.x += mini.plat.speed
        if(mini.playerOnSameY(app.By + app.pBHeight)):
            mini.chasePlayer(app.Bx, app.pBWidth)
            if (mini.tryAttack(app.Bx, app.pBWidth) and not app.attack):
                app.health -= mini.damage  # damage the player
                app.health = max(app.health, 0)
        else:
            mini.passiveWalk()
        mini.updateCooldown()
        mini.updateAnimation()
def updateBossAI(app):
    boss = app.boss
    speed = 5
    attackRange = conversion(6, app.width)

    # 1) move toward player center
    playerCenter = app.Bx + app.pBWidth/2
    bossCenter   = boss.x + boss.width/2
    if bossCenter < playerCenter:
        boss.x = min(boss.x + speed, boss.plat.x + boss.plat.width - boss.width)
    else:
        boss.x = max(boss.x - speed, boss.plat.x)

    # 2) melee if within range & cooldown ready
    if abs(bossCenter - playerCenter) < attackRange:
        if boss.attackCooldown == 0:
            app.health = max(0, app.health - boss.damage)
            boss.attackCooldown = 30  # frames until next boss swing

    # 3) tick boss cooldown & animation flag
    if boss.attackCooldown > 0:
        boss.attackCooldown -= 1
        boss.attack = True
    else:
        boss.attack = False

    boss.updateAnimation()
def updateAttackAnimation(app):
    if(not app.attack):
        if(app.keyPressed):  
            if(app.direc == "left"):
                if(app.count % 6 == 0):
                    app.spriteIndexB = (app.spriteIndexB+1) % 2 + 2
            elif(app.direc == "right"):
                if(app.count % 6 == 0):
                    app.spriteIndexB = (app.spriteIndexB+1) % 2 
        else:
            if(app.direc == "right"):
                app.spriteIndexB = 0
            else:
                app.spriteIndexB = 2
    app.Bdy += app.gravity 
    app.By += app.Bdy

def updateBossScreen(app):
    # switch to boss phase ONCE
    app.platforms = [Platform(False, 0, 93, 100, 7, 0, 
                                0, 0, "coral"),
                        Platform(True, 0, 75, 20, 3, 
                                0, 35, 5, "lightSalmon"),
                        Platform(True, 78, 75, 20, 3, 65, 
                                100, 5, "lightSalmon"),
                        Platform(True, 35, 60, 20, 3, 35, 65, 5, 
                                "lightSalmon")]
    app.minions = [Minions_1(10, 100, app.platforms[1]),
                    Minions_1(10, 100, app.platforms[3])]
    app.minionSprite = [CMUImage(Image.open("src/walk1.png")),
        CMUImage(Image.open("src/walk2.png")),
        CMUImage(Image.open("src/walk1_m.png")),
        CMUImage(Image.open("src/walk2_m.png")),
        CMUImage(Image.open("src/slash1.png")),
        CMUImage(Image.open("src/slash2.png")),
        CMUImage(Image.open("src/slash1_m.png")),
        CMUImage(Image.open("src/slash2_m.png"))]
    
    app.boss = Boss_1(30, 300, app.platforms[0])
    app.health = 100
    app.bossSpawned = True
        
#*****************************************************

def isTouching(app, x, y, width, height):
    appBottom = app.By + app.pBHeight
    otherbottom = y + height
    appRight = app.Bx + app.pBWidth
    otherRight = x + width
    if(appBottom >= y and otherbottom >= app.By 
        and app.Bx <= otherRight and x <= appRight):
        return True
    return False


def main():
    screenWidth, screenHeight = initalize()
    runApp(width=screenWidth, height=screenHeight)
main()


