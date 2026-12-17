from cmu_graphics import *
app.background = 'lightGreen'
app.width = 630
app.height = 550

Rect(20,50,30,500,fill = 'blue')

Rect(100,50,30,425,fill = 'blue')
Rect(180,50,30,425,fill = 'blue')
Rect(260,50,30,425,fill = 'blue')
Rect(340,50,30,425,fill = 'blue')
Rect(420,50,30,425,fill = 'blue')
Rect(500,50,30,425,fill = 'blue')

Rect(580,50,30,500,fill = 'blue')

Rect(20,50,590,20,fill = 'blue')
Rect(20,120,590,20,fill = 'blue')
Rect(20,190,590,20,fill = 'blue')
Rect(20,260,590,20,fill = 'blue')
Rect(20,330,590,20,fill = 'blue')
Rect(20,400,590,20,fill = 'blue')
Rect(20,470,590,20,fill = 'blue')

turn = 'red'
turnInticator = Label(turn.upper(),315,500,size = 20,bold = True,fill = turn)

peices = list
def makePiece(collum,turn):
    x = (collum*80)-30
    if turn == 'red':
        temp = Rect(x,50,50,50,fill = 'fireBrick',border = 'darkRed')
        temp.toBack()
        return temp
    else:
        temp = Rect(x,50,50,50,fill = 'yellow',border = 'goldenRod')
        temp.toBack()
        return temp  
def onMousePress(mouseX,mouseY):
    global turn
    makePiece(1,turn)
    
    if turn == 'red':
        turn = 'yellow'
    else:
        turn = 'red'

def onStep():
    global turn
    
    turnInticator.value = turn
    turnInticator.fill = turn
    
cmu_graphics.loop()