from turtle import Turtle
from random import choice

class Wall:

    def __init__(self):
        self.right = [self.SideBrick() for _ in range(12)]
        self.left = [self.SideBrick() for _ in range(12)]
        self.top = [self.Brick() for _ in range(23)]

        self.colors = ["green", "yellow", "blue", "purple", "brown", "orange"]

        self.row_y = 0

        self.bricks = []


        self.lay_sides()
        self.lay_top()


        self.lay_row(count=5, solid=5)
        self.lay_row(count=20, solid=0)
        self.lay_row(count=5, solid=5)
        self.lay_row(count=20, solid=0)
        self.lay_row(count=20, solid=0)
        self.lay_row(count=20, solid=0)
        self.lay_row(count=5, solid=5)
        self.lay_row(count=20, solid=0)
        self.lay_row(count=5, solid=5)


    def lay_sides(self):
        y = 440
        for n in range(0, len(self.right)):
            self.right[n].goto(925, y)
            self.left[n].goto(-935, y)

            y -= 85

    def lay_top(self):
        y = 505
        x = -940
        for brick in self.top:
            brick.goto(x, y)

            x += 85

    def lay_row(self, count, solid):
        row = []
        spacing = 1700 / count
        x = - 860
        row_color = choice(self.colors)


        if solid == count:
            for n in range (0, count + 1):
                brick = self.Brick(color="red", is_solid=True)
                brick.goto(x, self.row_y)
                row.append(brick)
                x += spacing

        elif solid > 0:
            solid_index = int(count / solid)
            for n in range (0, count + 1):
                brick = self.Brick(color="red" if n % solid_index == 0 else row_color, is_solid=n % solid_index == 0)
                brick.goto(x, self.row_y)
                row.append(brick)
                x += spacing
            self.colors.remove(row_color)
        else:
            for n in range(0, count + 1):
                brick = self.Brick(color=row_color, is_solid=False)
                brick.goto(x, self.row_y)
                row.append(brick)
                x += spacing
            self.colors.remove(row_color)

        self.bricks.append(row)

        self.row_y += 45


    class Brick(Turtle):

        def __init__(self, **kwargs):
            super().__init__()

            self.shape("square")
            self.turtlesize(2, 4)
            self.color("red")
            if "color" in kwargs.keys():
                self.color(kwargs["color"])
            self.penup()

            self.is_breakable = False
            if "is_solid" in kwargs.keys():
                self.is_solid = kwargs["is_solid"]

    class SideBrick(Brick):

        def __init__(self):
            super().__init__()
            self.turtlesize(4, 2)

            self.is_solid = False

