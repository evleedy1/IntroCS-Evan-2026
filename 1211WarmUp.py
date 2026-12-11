from cmu_graphics import *
app.width = 800
app.height = 500
c = Circle(50,250,20,fill = 'blue')
s = Rect(250,450,35,10,fill = 'red')
def onKeyHold(keys):
    if 'space' in keys:
        c.centerX += 10
def onStep():
    c.centerY -= 1
cmu_graphics.loop()