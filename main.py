from turtle import Turtle, Screen
from paddle import Paddle


screen = Screen()
screen.bgcolor("black")
screen.title("Pong")
screen.setup(width=800, height=600)

paddle = Paddle()

screen.listen()
screen.onkeypress(paddle.move_up, "Up")
screen.onkeypress(paddle.move_down, "Down")

game_is_on = True

while game_is_on:
    screen.update()


screen.exitonclick()
