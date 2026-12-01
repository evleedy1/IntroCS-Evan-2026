from cmu_graphics import *

def addPresent():
    present = Rect(55, 195, 50, 50, fill='royalBlue', border='navy')
    present.sent = False
    return present
def addRibbon():
    return Group(Rect(70,185,25,10,fill = 'orange',rotateAngle = -30),Rect(65,185,25,10,fill = 'orange',rotateAngle = 30))
def addTag():
    return Rect(205, 105, 35, 20, fill='white', border='black')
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
redButton = Circle(55, 332, 16, fill='red')
greenButton = Circle(105, 332, 16, fill='green')
ribbonButton = Circle(155, 332, 16, fill='gold')
Label('RED', 55, 360, fill='white')
Label('GREEN', 105, 360, fill='white')
Label('RIBBON', 155, 360, fill='white')
status = Label('Ready', 280, 340, fill='white', size=14)
# Movable gift tag

Label('Add Tag', 225, 98)
tag = addTag()
holdingTag = False

addPresentButton = Rect(240,355,80,20,fill='gray', border='black')
Label("Add present",280,365,fill = 'white', size = 12)

sendPresentButton = Rect(330,305,50,70,fill='red', border='black')
Label('Send!',355,340,fill = 'white', size = 15)
Rect(300,65,70,50,fill='slateGray', border='black')

sentPresentCounter = Label(0,335,90,fill = 'white', size = 40)
Label('Sent Gifts',335,57,size = 15,bold = True)
# Add your own shapes here.




def onMousePress(mouseX,mouseY):
    
    if(addPresentButton.contains(mouseX,mouseY) and presents[-1].centerX >= 200):# if the new present button is pressed and the last present has been sent 
        presents.append(addPresent()) # add another pressent
        
    if(sendPresentButton.contains(mouseX,mouseY)): # if the send present button is clicked
        presents[-1].sent = True
        
        
    if(redButton.contains(mouseX,mouseY)):
       presents[-1].fill = 'red'
       #presents[-1].border = 'darkRed'
       
    if(greenButton.contains(mouseX,mouseY)):
       presents[-1].fill = 'green'
       #presents[-1].border = 'darkGreen'
       
    if(ribbonButton.contains(mouseX,mouseY) and not presents[-1].centerX >= 200):
        presents[-1] = Group(presents[-1],addRibbon())
        presents[-1].sent = False
    
    
def onStep():
    for present in presents: # for each Present 
        if (present.sent == True): # if sent is true move it along the conveyer
            present.centerX += 5 # needs to be multipul of 335
            if (present.centerX >= 335 and present.centerX <= 350):
                sentPresentCounter.value += 1
                present.visible = False
                present.sent = False
                
def onMouseDrag(mouseX,mouseY):
    global holdingTag
    if (tag.contains(mouseX,mouseY)):
        holdingTag = True
        tag.centerX = mouseX
        tag.centerY = mouseY
        
def onMouseRelease(mouseX,mouseY):
    global tag
    global holdingTag
    if (presents[-1].contains(mouseX,mouseY) and holdingTag):
        message = app.getTextInput('Enter Message')
        presents[-1] = Group(presents[-1],tag,Label(message,tag.centerX,tag.centerY,size = 10))
        presents[-1].sent = False
    else:
        tag.visible = False
        
    holdingTag = False
    tag = addTag()
        
    
cmu_graphics.loop()
