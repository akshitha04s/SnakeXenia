from turtle import Turtle
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("blue")
        self.penup()
        self.shapesize(0.5,0.5,1)
        self.refresh()
    def refresh(self):
        xcor=random.randint(-280,280)
        ycor=random.randint(-270,270)
        self.goto(xcor,ycor)