from random import randint
from time import sleep
from turtle import Screen

from ball import Ball
from board import Board
from wall import Wall

window = Screen()
window.bgcolor("black")
window.screensize(canvwidth=1920, canvheight=1080)
window.setup(1920, 1080)
window.tracer(10)

board = Board()
wall = Wall()
ball = Ball()

game_is_on = False


def start_game():
    global ball
    while True:
        ball.move()

        if ball.ycor() <= -490:
            if ball.hits_board(board):
                ball.bounce_from_board(board)
            else:
                ball.setheading(randint(60, 120))
                return

        row_y = -30
        for row in wall.bricks:

            if row_y <= ball.ycor() <= row_y + 60:
                for brick in row:
                    if ball.xcor() - 52 < brick.xcor() < ball.xcor() + 52:
                        if ball.ycor() <= row_y + 5 or ball.ycor() >= row_y + 45:
                            ball.vertical_bounce()
                        else:
                            ball.horizontal_bounce()

                        if not brick.is_solid:
                            brick.goto(-1000, -1000)

            row_y += 45

        window.update()
        sleep(0.0001)


window.onkeypress(board.move_right, "Right")
window.onkeypress(board.move_left, "Left")
window.onkeypress(start_game, " ")

window.listen()

while True:
    ball.follow(board)
    window.update()
    sleep(0.001)
