from cmu_graphics import *
import random
app.background = 'skyBlue'

message = Label('',200,350,size = 20)
def onMousePress(mouseX,mouseY):
    chance = random.random()
    if chance < 0.05:
        color = 'gold'
    elif chance < 0.25:
        color = 'silver'
    else:
        color = 'blue'
    Star(mouseX,mouseY,25,5,fill = color)
    message.value = color + ' star!'
cmu_graphics.loop()