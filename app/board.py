from turtle import Turtle


class Board(Turtle):

    def __init__(self):
        super().__init__()
        self.turtlesize(1, 10)
        self.shape("square")
        self.color("white")
        self.penup()
        self.speed(10)
        self.recenter()

    def move_right(self):
        if self.xcor() < 800:
            self.forward(20)

    def move_left(self):
        if self.xcor() > - 802:
            self.backward(20)

    def recenter(self):
        self.goto(500, -500)


