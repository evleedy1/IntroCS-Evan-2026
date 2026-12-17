from cmu_graphics import *
#Evan
'''
Press on the red or green buttons to Change the color of the present
Press the Ribbon button to add a ribbon to the present
Click and drag on the tag. If you drop it on the present you can enter something to be put on the tag
'''
colors = ['red','green','blue']
names = ['Evan','Hunter','Conner','Ian']

wantedColor = None
wantedName = None
wantedRibbon = None
setColor = None
setName = None
setRibbon = None


    
# a few helper functions for making stuff
def addPresent():
    present = Rect(55, 195, 50, 50, fill='royalBlue', border='navy')
    present.sent = False
    return present
def addRibbon():
    return Group(Rect(70,185,25,10,fill = 'orange',rotateAngle = -30),Rect(65,185,25,10,fill = 'orange',rotateAngle = 30))
def addTag():
    return Rect(190, 320, 35, 20, fill='white', border='black')

def newReqs():
    global wantedColor
    global wantedName
    global wantedRibbon
    global colors
    global names
    
    wantedColor = choice(colors)
    wantedName = choice(names)
    
    wantedRibbon = random()
    if wantedRibbon >= 0.5:
        wantedRibbon = True
    else:
        wantedRibbon = False
    colorLabel.value = 'Color: ' + wantedColor
    nameLabel.value = 'Name: ' + wantedName
    ribbonLabel.value = 'Ribbon? : ' + str(wantedRibbon)
        
#workshop visual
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
# list of presents
presents = list()
presents.append(addPresent())
# Control panel
#Buttons and their labels
Rect(15, 300, 370, 85, fill='slateGray', border='black')
redButton = Circle(55, 332, 16, fill='red')
greenButton = Circle(105, 332, 16, fill='green')
ribbonButton = Circle(155, 332, 16, fill='gold')
Label('RED', 55, 360, fill='white')
Label('GREEN', 105, 360, fill='white')
Label('RIBBON', 155, 360, fill='white')
status = Label('Ready', 280, 340, fill='white', size=14)
# Movable gift tag

Label('Add Tag', 210, 350, fill = 'white')
tag = addTag()
holdingTag = False

addPresentButton = Rect(240,355,80,20,fill='gray', border='black')
Label("Add present",280,365,fill = 'white', size = 12)

sendPresentButton = Rect(330,305,50,70,fill='red', border='black')
Label('Send!',355,340,fill = 'white', size = 15)
Rect(300,65,70,50,fill='slateGray', border='black')

sentPresentCounter = Label(0,335,90,fill = 'white', size = 40)
Label('Sent Gifts',335,57,size = 15,bold = True)



Rect(150,65,100,120,fill = 'white',border = 'black')
colorLabel = Label(0,200,80)
nameLabel = Label(0,200,100)
ribbonLabel = Label(0, 200,120)
newReqs()

def onMousePress(mouseX,mouseY):
    
    lastPresentSent = presents[-1].centerX >= 200 # if the present is on the left of the screen it has been sent
    if(addPresentButton.contains(mouseX,mouseY) and lastPresentSent):# if the new present button is pressed and the last present has been sent 
        presents.append(addPresent()) # add another pressent
        
    if(sendPresentButton.contains(mouseX,mouseY)): # if the send present button is clicked
        presents[-1].sent = True
        if (setColor == wantedColor and setName == wantedName and setRibbon == wantedRibbon):
            print('correct')
        newReqs()
        
        
    if(redButton.contains(mouseX,mouseY)): # if the red button is pressed
        global setColor
        setColor = 'red'
        presents[-1].fill = 'red' # set the fill to red
       
       #presents[-1].border = 'darkRed'
       
    if(greenButton.contains(mouseX,mouseY)): # if the green button is pressed
        global setColor
        setColor = 'green'
        presents[-1].fill = 'green' # set the fill to green
       #presents[-1].border = 'darkGreen'
       
    if(ribbonButton.contains(mouseX,mouseY) and not lastPresentSent): # if the ribbon button was pressed and the present hasn't been sent
        presents[-1] = Group(presents[-1],addRibbon()) # add the present to a group with a ribbon and put it in the list
        presents[-1].sent = False # re-assign the sent property  - i do this a few times, it's very scuffed
        setRibbon = True
    
    
def onStep():
    for present in presents: # for each Present 
        if (present.sent == True): # if sent is true move it along the conveyer
            present.centerX += 5 # needs to be multipul of 335
            if (present.centerX >= 335 and present.centerX <= 350): # if the present is in the shiping zone
                sentPresentCounter.value += 1 # increment the counter
                present.visible = False # hide the present
                present.sent = False # set sent to false so it stops moving
                
def onMouseDrag(mouseX,mouseY): # runs when the mouse is down and moving
    global holdingTag
    if (tag.contains(mouseX,mouseY)):# if the mouse is on the tag
        holdingTag = True
        # move the tag to the mouse
        tag.centerX = mouseX
        tag.centerY = mouseY
        
def onMouseRelease(mouseX,mouseY):
    global tag
    global holdingTag
    global setName
    if (presents[-1].contains(mouseX,mouseY) and holdingTag):# if the mouse is on the present an the user is holding a tag
        message = app.getTextInput('Enter Message')# get the text for the tag
        setName = message
        presents[-1] = Group(presents[-1],tag,Label(message,tag.centerX,tag.centerY,size = 10))# make a group with the existing present a label with the text and the tag
        presents[-1].sent = False
    else:
        tag.visible = False # otherwise hide the tag
        
    holdingTag = False
    tag = addTag()
        
    
cmu_graphics.loop()
