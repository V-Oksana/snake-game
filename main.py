from turtle import Screen
import time

from food import Food
from scoreboard import Score
from snake import Snake


screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
score = Score()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_on = True

while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        score.increase_score()

    if snake.head.xcor() > 300 or snake.head.xcor() < -300 or snake.head.ycor() > 300 or snake.head.ycor() < -300:
        # game_on = False
        # score.game_over()
        score.reset()
        snake.reset()

    for seg in snake.all_snake_segments[1:]:
        if snake.head.distance(seg) < 10:
            # game_on = False
            # score.game_over()
            score.reset()
            snake.reset()

screen.exitonclick()