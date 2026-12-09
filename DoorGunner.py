from cmu_graphics import *
import random
def makePlane():
    behavior = random.randint(0,3)
    ''' behaviors
    3 - fall back
    2 - back then hover
    1 - forward
    0 - forward then hover
    '''
    match behavior:
        case 0:
            startX,startY = -100,200
        case 1:
            startX,startY = -100,200
        case 2:
            startX,startY = 500,200
        case 3:
            startX,startY = 500,200
        case _:
            raise execption('how?')
    plane = Rect(0,0,100,30,fill = 'purple',border = 'black')
    plane.centerX,plane.centerY = startX,startY
    plane.behavior = behavior
    

cannonPitch = 0
connonYaw = 0 
cannon = Rect(190,320,20,100)
mouseX = 0
mouseY = 0
horizon = Line(0,200,400,200)
target = Circle(0,0,5)

makePlane()
def onMouseMove(x,y):
    global mouseX
    global mouseY
    mouseX = x
    mouseY = y
    
    
def onStep():
    global mouseX
    global mouseY
   
    cannon.centerX,cannon.centerY= 200,350
    cannonYaw = angleTo(cannon.centerX,cannon.centerY,mouseX,mouseY)
    
    cannon.rotateAngle = cannonYaw
    
    
    
cmu_graphics.loop()