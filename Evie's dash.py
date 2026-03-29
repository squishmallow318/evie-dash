from cmu_graphics import *
import random
width = 1200
height = 618
app.height = height
app.width = width
app.background = 'lightCyan'

app.jump = False
app.lose = False
app.gravity = 3

app.winNumber =10
app.score =0
app.WIN = False

Evie = Group(Rect(451, 568, 50, 50, fill='lavender', border=None, borderWidth=2,
    opacity=100, rotateAngle=0, dashes=False, align='left-top',
    visible=True),Rect(460, 580, 30, 30, fill='pink', border=None, borderWidth=2,
    opacity=100, rotateAngle=0, dashes=False, align='left-top',
    visible=True),Line(480, 590, 480, 600, fill='aqua', lineWidth=2, dashes=False, opacity=100,
    visible=True, arrowStart=False, arrowEnd=False),Line(469, 590, 469, 600, fill='aqua', lineWidth=2, dashes=False, opacity=100,
    visible=True, arrowStart=False, arrowEnd=False),Circle(459, 599, 5, fill='lavenderBlush', border=None,
    borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
    align='center', visible=True),Circle(490, 599, 5, fill='lavenderBlush', border=None,
    borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
    align='center', visible=True)
)

#trophy = Group(Arc(600, 430, 50, 50, 90, 180, fill='gold',
    #border=None, borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
    #visible=False),Rect(600, 455, 8, 29, fill='black', border=None, borderWidth=2,
   #  opacity=100, rotateAngle=0, dashes=False, align='left-top',
    # visible=False),)



evilSpikes = []
def makeSpike():
    evilSpike =RegularPolygon(1220, 600, 29, 3, fill='salmon', border=None,
               borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
               align='center', visible=True)
    evilSpikes.append(evilSpike)

jumpingSqaures = []
def makeSquare ():
    jumpingSqaure =Rect(1200, random.randint(app.height - 81, app.height-62), 62, 62, fill= 'lightYellow', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=False)
    jumpingSqaures.append(jumpingSqaure)


    
makeSpike()
makeSquare()

Evie.dy = 0

Evie.bottom = 618
def onKeyHold(space):
    if not app.jump:
        Evie.dy = -37
        app.jump = True
app.count = 0
app.distance = random.randint(32, 71)
numberAttack= Label (app.score,  600, 18, size=50, font='arial', bold=False,
        italic=False, fill='pink', border=None, borderWidth=2, opacity=100,
        rotateAngle=0, align='center', visible=True)
listedSpikes = []
def onStep():
    numberAttack.value = app.score
    
    if not app.WIN and not app.lose:
        app.count +=1
        if app.count >= app.distance:
            makeSpike()
            app.count = 0
            app.distance = random.randint(32, 71)
        for e in evilSpikes:
            e.centerX -=7
            if Evie.hitsShape(e):

                Rect(0, 0, 1200, 618, fill= 'red', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=True)

                Label("YOU LOSE!!!", 600, 309, size=50, font='arial', bold=False,
        italic=False, fill='crimson', border=None, borderWidth=2, opacity=100,
        rotateAngle=0, align='center', visible=True)
                numberAttack.toFront()
                
                app.lose = True
            if Evie.left>e.centerX + e.radius:
                if e not in listedSpikes:
                    app.score += 1
                listedSpikes.append (e)

                
        for j in jumpingSqaures:
            j.centerX -=7

        if app.jump:
            Evie.dy += app.gravity
            Evie.top+= Evie.dy
            if Evie.bottom>=618:
                Evie.bottom = 618
                app.jump = False

        if app.score >= app.winNumber:
            Rect(0, 0, 1200, 618, fill= 'yellow', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=True)

            Label("YOU WIN!!!", 600, 309, size=50, font='arial', bold=False,
        italic=False, fill='gold', border=None, borderWidth=2, opacity=100,
        rotateAngle=0, align='center', visible=True)
            numberAttack.toFront()
                
            app.WIN = True


app.stepsPerSecond = 30


cmu_graphics.run()