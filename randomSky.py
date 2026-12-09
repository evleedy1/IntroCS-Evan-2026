from cmu_graphics import *
import random
app.width = 900
app.height =  500
app.background = gradient(rgb(0,0,70),'black',start = 'bottom')
meteors = list()

def makeStar(x,y):
    col = rgb(random.randint(240,255),random.randint(240,255),random.randint(240,255))
    return Star(x,y,random.randint(3,12),random.randint(4,8),opacity = random.randint(40,100),fill = 'white')

def makePlanet(x,y):
    col = rgb(random.randint(0,255),random.randint(0,255),random.randint(0,255))
    return Circle(x,y,random.randint(15,60),fill = col)
def makeMeteor(x,y):
    return Circle(x,y,1,fill = 'white')

def onMousePress(mouseX,mouseY):
    makeStar(mouseX,mouseY)
    
def onKeyPress(key):
    randomX,randomY = random.randint(25, app.width - 25),random.randint(25,app.height - 25)
    if key == 'space':
        star = makeStar(randomX,randomY)
        star.toBack()
    if key == 'p':
        makePlanet(randomX,randomY)
def onStep():
    global meteors
    chance = random.random()
    randomX,randomY = random.randint(25, app.width - 25),random.randint(25,app.height - 25)
    if chance < 0.005:
        for i in range(10):
            meteors.append(makeMeteor(randomX + random.randint(0,50),randomY + random.randint(0,50)))
    elif chance < 0.01:
        meteors.append(makeMeteor(randomX,randomY))
        
    for meteor in meteors:
        meteor.centerY +=10
        meteor.centerX -=25
        

cmu_graphics.loop()