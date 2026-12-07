from cmu_graphics import *

c  = Circle(200,200,100)

def onKeyHold(keys):
    if ('left' in keys):
        c.centerX -= 3
        c.fill = 'red'
    if ('right' in keys):
        c.centerX += 3
        c.fill = 'blue'
cmu_graphics.loop()