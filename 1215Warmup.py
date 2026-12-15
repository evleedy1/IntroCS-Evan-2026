from cmu_graphics import *
import random
app.width = 400
app.height = 600
c = Circle(0,200,random.randint(50,100),fill = choice(['red','blue','green','yellow']))
t = 0
def onStep():
    global t
    t +=1
    if (t % 9 == 0):
        c.fill = choice(['red','blue','green','yellow'])
         
    c.centerX += 1
cmu_graphics.loop()