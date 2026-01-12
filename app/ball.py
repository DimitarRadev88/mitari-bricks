from turtle import Turtle
from random import randint


class Ball(Turtle):

    def __init__(self):
        super().__init__()

        self.penup()
        self.shape("circle")
        self.color("white")
        self.goto(0, -480)

        self.setheading(randint(80, 100))

    def move(self):
        self.forward(1)

        ball_hit_top_wall = self.ycor() > 470
        ball_hit_side_wall = self.xcor() > 900 or self.xcor() < -910

        if ball_hit_top_wall:
            self.vertical_bounce()

        if ball_hit_side_wall:
            self.horizontal_bounce()

    def follow(self, board):
        self.goto(board.xcor(), -480)

    def horizontal_bounce(self):
        if self.heading() < 180:
            self.setheading(180 - self.heading())
        else:
            self.setheading(540 - self.heading())

        self.forward(5)

    def vertical_bounce(self):
        self.setheading(360 - self.heading())

        self.forward(5)

    def bounce_from_board(self, board):
        self.setheading(90 + (board.xcor() - self.xcor()) / 2)

        self.forward(5)

    def hits_board(self, board):
        return self.xcor() - 120 <= board.xcor() <= self.xcor() + 120
