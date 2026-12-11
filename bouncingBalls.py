from cmu_graphics import *
app.width = 400
app.height = 400
b1 = Circle(25,25,10,fill = 'lightBlue')
b2 = Circle(25,200,10,fill = 'red')
b3 = Circle(25,375,10,fill = 'lightGreen')
b4 = Circle(375,25,10,fill = 'yellow')
b5 = Circle(375,200,10,fill = 'blue')
b6 = Circle(375,375,10,fill = 'magenta')
b7 = Circle(200,25,10,fill = 'green')
b8 = Circle(200,375,10,fill = 'purple')

def onStep():
    #corners
    b1.centerX += 2
    b1.centerY += 2
    b3.centerX += 2
    b3.centerY -= 2
    b4.centerX -= 2
    b4.centerY += 2
    b6.centerX -= 2
    b6.centerY -= 2
    #sides
    b2.centerX += 2
    b5.centerX -= 2
    b7.centerY += 2
    b8.centerY -= 2
cmu_graphics.loop()