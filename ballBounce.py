from cmu_graphics import *
b = Circle(200,200,10,fill = 'blue')
# velocity
b.velX = 5
b.velY = 2

def onStep():
    bounciness = 1
    b.centerX += b.velX
    b.centerY += b.velY
    b.velY += 1
    if (b.right >= app.width or b.left <= 0 ):
        b.velX = -b.velX * bounciness
    if (b.top <= 0 or b.bottom >= app.height):
        b.velY = -b.velY * bounciness
    

cmu_graphics.loop()