from cmu_graphics import *
#evan
#press space to make the man jump
app.background = gradient('yellow','orange','red')

counter = Label(0,20,20)
Label('Jumps',50,20)

face = Circle(200,135,25) # head
eyesMouth = Group(Line(190,145,210,145, fill = 'white'),Circle(190,130,5,fill = 'white'),Circle(210,130,5,fill = 'white'))
head = Group(face,eyesMouth)

body = Line(200,160,200,240)
# arms
leftArm = Line(200,185,150,175)
rightArm = Line(200,185,250,175)
#legs
rightLeg = Line(200,240,230,300)
leftLeg = Line(200,240,170,300)
stick = Group( head, body, leftArm, rightArm)#, rightLeg, leftLeg)
stick.bottom = 240
def onKeyPress(key):
    if key == 'space':
        stick.bottom = 130
        leftLeg.y1 = 130
        rightLeg.y1 = 130
        leftLeg.y2 = 100
        rightLeg.y2 = 100
        eyesMouth.fill = 'orange'
        counter.value += 1
def onKeyRelease(key):
    stick.bottom = 240
    leftLeg.y1 = 240
    rightLeg.y1 = 240
    leftLeg.y2 = 300
    rightLeg.y2 = 300
    eyesMouth.fill = 'white'
    
cmu_graphics.loop()