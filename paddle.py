from cmu_graphics import *
import random
app.width = 800
app.height = 500
c1 = Circle(250,0,20,fill = 'blue')
c1.falling = False
s1 = Rect(250,450,50,10,fill = 'red')

def onKeyHold(keys):
    if 'left' in keys:
        s1.centerX -= 5
    if 'right' in keys:
        s1.centerX += 5
    if 'space'  in keys:
        c1.falling = True
        c1.centerY = -20
        c1.centerX = random.randint(20,480)
def onStep():
    if c1.falling:
        c1.centerY += 5
    else:
        c1.centerY -= 5
        
    if c1.hitsShape(s1):
        c1.falling = False


cmu_graphics.loop()