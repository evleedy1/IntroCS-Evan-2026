from cmu_graphics import *
import random
app.background = 'skyBlue'

die1 = Label(1,100,200,size = 40)
die2 = Label(1,300,200,size = 40)

def onKeyPress(key):
   die1.value = random.randint(1,6)
   die2.value = random.randint(1,6)
cmu_graphics.loop()