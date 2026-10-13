from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0,280)
    def countscore(self,count):
        self.count=count
        self.clear()
        self.write(arg=f"Score={count}",align="center",move=False)
    def gameover(self):
        self.goto((0,0))
        self.write(arg="GAME OVER",align="center",move=False)