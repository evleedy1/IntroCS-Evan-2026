from cmu_graphics import *
import random
'''
ball = Circle(50,200,20,fill = 'red')
ball.xVel = 5
ball.yVel = 5
square = Rect(200,200,20,20,fill = 'blue')
square.xVel = -5
square.yVel = 3
'''
balls = list()
for i in range(5):
    temp = Circle(random.randint(50,350),random.randint(50,350),20,fill = 'red')
    temp.xVel = random.randint(0,5)
    temp.yVel = random.randint(0,5)
    balls.append(temp)
def onStep():
    
    for b in balls:
        
        if (b.left <= 0 or b.right >= app.width):
            b.xVel *= -1
        if (b.top <= 0 or b.bottom >= app.height):
            b.yVel *= -1
    
        b.centerX += b.xVel
        b.centerY += b.yVel
cmu_graphics.loop()