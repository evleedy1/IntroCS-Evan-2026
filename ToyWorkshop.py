from cmu_graphics import *

def addPresent():
    present = Rect(55, 195, 50, 50, fill='royalBlue', border='navy')
    present.sent = False
    return present

app.background = 'wheat'
Rect(0, 0, 400, 48, fill='darkGreen')
Label('SANTA\'S TOY WORKSHOP', 200, 24, fill='white', size=20, bold=True)
# Workshop wall and window
Rect(20, 65, 110, 95, fill='lightSkyBlue', border='saddleBrown', borderWidth=5)
Line(75, 65, 75, 160, fill='saddleBrown', lineWidth=4)
Line(20, 112, 130, 112, fill='saddleBrown', lineWidth=4)
# Conveyor and shipping zone
Rect(15, 245, 370, 42, fill='dimGray', border='black')
Circle(36, 266, 13, fill='silver')
Circle(364, 266, 13, fill='silver')
Rect(300, 175, 85, 70, fill=None, border='darkGreen', borderWidth=3, dashes=True)
Label('SHIP HERE', 342, 165, fill='darkGreen', bold=True)
presents = list()
presents.append(addPresent())
# Control panel
Rect(15, 300, 370, 85, fill='slateGray', border='black')
Circle(55, 332, 16, fill='red')
Circle(105, 332, 16, fill='green')
Circle(155, 332, 16, fill='gold')
Label('RED', 55, 360, fill='white')
Label('GREEN', 105, 360, fill='white')
Label('RIBBON', 155, 360, fill='white')
status = Label('Ready', 280, 340, fill='white', size=14)
# Movable gift tag
tag = Rect(205, 105, 35, 20, fill='white', border='black')
addPresentButton = Rect(240,355,80,20,fill='gray', border='black')
Label("Add present",280,365,fill = 'white', size = 12)

# Add your own shapes here.

# Write your event functions here.


def onMouseClick(mouseX,mouseY):
    if(addPresentButton.contains(mouseX,mouseY) and presents[-1].sent == True):
        presents.append(addPresent())
    for present in presents:
        if (present.sent == True):
            present.centerX += 5
    if (
    
cmu_graphics.loop()
