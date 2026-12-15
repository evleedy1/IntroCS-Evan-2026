from cmu_graphics import *
import random

b = Circle(200,200,10,fill = 'red')
s = Star(200,200,30,5,fill = 'yellow')
i = Image('DVD_video_logo.png',100,100,height = 50,width = 50)
ballDir = True
starDir = False

def onStep():
    global ballDir
    global starDir
    
    if ballDir:
        b.centerX += 3
    else:
        b.centerX -= 3
    if b.left <= 0 or b.right >= app.width:
        ballDir = not ballDir
        #print('t')
        if random.random() < 0.5:
            b.fill = choice(['red','blue','green','yellow'])
    if starDir:
        s.centerY += 5
    else:
        s.centerY -= 5
    if s.top <= 0 or s.bottom >= app.height:
        starDir = not starDir
        if random.random() < 0.2:
            if random.random() < 0.5:
                s.centerX += 50
            else:
                s.centerX -= 50
def onKeyHold(keys):
    if ('up' in keys):
        i.centerY -= 3
    if ('down' in keys):
        i.centerY += 3
    if ('left' in keys):
        i.centerX -= 3
    if ('right' in keys):
        i.centerX += 3
cmu_graphics.loop()