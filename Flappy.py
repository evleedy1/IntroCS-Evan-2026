from cmu_graphics import *
import random

app.background = "skyBlue"

birdVelocity = 3

Rect(0,380,400,20,fill = 'brown')
Rect(0,370,400,10,fill = 'green')
bird = Circle(125,200,10,fill = 'yellow')
def makePipe():
    height = random.randint(50,380)
    width = 100
    return Rect(400,0,50,height,fill = 'lightGreen'),Rect(400,height+width,50,500,fill = 'lightGreen')

#time = 0
pipeTime = 0
pipeInterval =  120
pipes = list()
def onKeyPress(key):
    global birdVelocity
    
    birdVelocity = -5

def onStep():
    global birdVelocity
    global pipeTime
    global pipeInterval
    global pipes
    
    pipeTime += 1
    
    if pipeTime > pipeInterval:
        pipeTime = 0
        pipe = makePipe()
        pipes.append(pipe[0])
        pipes.append(pipe[1])
        
    birdVelocity += 0.3
    
    if bird.bottom > 370:
        birdVelocity = 0
        
    bird.centerY += birdVelocity
    
    for pipe in pipes:
        pipe.centerX -= 2
        if (bird.hitsShape(pipe)):
            Label('You Lost',200,200,size = 50)
    
cmu_graphics.loop()