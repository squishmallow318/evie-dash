from cmu_graphics import *
width = 1200
height = 618
app.height = height
app.width = width
app.background = 'lightCyan'

app.jump = False
app.lose = False
app.gravity = 1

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

Evie.dy = 0

Evie.bottom = 618
def onKeyPress(space):
    Evie.dy = -10
    app.jump = True
def onStep():
    if app.jump:
        print(Evie.bottom)
        if Evie.bottom>=618:
            Evie.bottom = 618
            app.jump = False 
        Evie.dy += app.gravity
        Evie.top+= Evie.dy
        



cmu_graphics.run()