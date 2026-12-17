from cmu_graphics import *
ball1 = Circle(100,200,20)
line1 = Rect(0,150,10,100)
line2 = Rect(390,150,10,100)
ball1.dir = 'r'
def onStep():
    if(ball1.dir == 'r'):
        ball1.centerX += 5
    else:
        ball1.centerX -= 5
    if ball1.hitsShape(line2):
        ball1.dir = 'l'
    if ball1.hitsShape(line1):
        ball1.dir = 'r'
cmu_graphics.loop()