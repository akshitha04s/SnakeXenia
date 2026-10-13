from turtle import Turtle,Screen
from Food import Food
from Scoreboard import Scoreboard
from Snake import Snake
import time
screen=Screen()
screen.setup(600,600)
letsbegin=screen.textinput("Welcome to snake xdnia","shall we start")
screen.bgcolor("black")
screen.tracer(0)
snake=Snake()
score=Scoreboard()
score.countscore(0)
count=0
food=Food()
screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")
gameon=True
while gameon:
    screen.update()
    time.sleep(0.1)
    snake.move()
    snake.checkwall()
    if snake.head.distance(food)<15:
        count+=1
        score.countscore(count)
        snake.extend()
        food.refresh()
        # Tail collision (Only check if the snake has a body to bite!)
    if len(snake.segments) > 3:
        for i in snake.segments[3:]: # Skip the first few segments near the head
            if snake.head.distance(i) < 10:
                score.gameover()
                screen.update()
                gameon = False
