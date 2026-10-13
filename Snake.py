from turtle import Turtle
class Snake:
    def __init__(self):
        self.segments=[]
        self.headcreation((0,0))
        self.head=self.segments[0]
    def headcreation(self,pp):
            newsnake=Turtle("square")
            newsnake.color("white")
            newsnake.penup()
            newsnake.goto(pp)
            self.segments.append(newsnake)
    def add(self,p):
            self.p=p
            newsnake=Turtle("square")
            newsnake.color("white")
            newsnake.penup()
            newsnake.goto(p)
            self.segments.append(newsnake)
    def extend(self):
        self.add(self.segments[-1].pos())
    def move(self):
        for segnum in range(len(self.segments)-1,0,-1):
            newx=self.segments[segnum-1].xcor()
            newy=self.segments[segnum-1].ycor()
            self.segments[segnum].goto(newx,newy)
        self.head.forward(20)
    def up(self):
        if self.segments[0].heading()!=270:
              self.segments[0].setheading(90)
    def down(self):
        if self.segments[0].heading()!=90:
             self.segments[0].setheading(270)
    def right(self):
        if self.segments[0].heading()!=180:
                 self.segments[0].setheading(0)
    def left(self):
        if self.segments[0].heading()!=0:
                  self.segments[0].setheading(180)
    def checkwall(self):
        # 1. Check Left and Right Walls (X-axis)
        if self.head.xcor() > 290:       # If it goes off the right edge
            self.head.setx(-290)        # Teleport to the left edge
        elif self.head.xcor() < -290:    # If it goes off the left edge
            self.head.setx(290)         # Teleport to the right edge

        # 2. Check Top and Bottom Walls (Y-axis)
        if self.head.ycor() > 290:       # If it goes off the top edge
            self.head.sety(-290)        # Teleport to the bottom edge
        elif self.head.ycor() < -290:    # If it goes off the bottom edge
            self.head.sety(290)         # Teleport to the top edge

            
        