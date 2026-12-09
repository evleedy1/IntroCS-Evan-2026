from cmu_graphics import *
from random import *
app.background = 'skyBlue'

s = Star(100,200,20,8,fill = 'blue')

def onKeyPress(key):
    if key == 'right':
        s.centerX += 10
    if s.centerX > 250:
        s.fill= 'green'
cmu_graphics.loop()