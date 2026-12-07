from cmu_graphics import *
cannonPitch = 0
connonYaw = 0 
cannon = Rect(190,320,20,100)
mouseX = 0
mouseY = 0
horizon = Line(0,200,400,200)
target = Circle(0,0,5)
def onMouseMove(x,y):
    global mouseX
    global mouseY
    mouseX = x
    mouseY = y
    
    
def onStep():
    global mouseX
    global mouseY
    
    cannonYaw = angleTo(cannon.centerX,cannon.centerY,mouseX,mouseY)
    cannon.rotateAngle = cannonYaw
    if mouseY > 0 :
        cannon.height = mouseY
    
    
cmu_graphics.loop()