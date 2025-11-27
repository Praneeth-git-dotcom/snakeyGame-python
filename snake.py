from turtle import Turtle

POSITION_INDEX = [(0,0), (-20, 0), (-40, 0)]
class Snake:
    def __init__(self):
        self.n_segment = []
        self.create_snake()
        self.head = self.n_segment[0]

    def create_snake(self):
        for position in POSITION_INDEX:
            self.add_segment(position)

    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.n_segment.append(new_segment)

    def extend(self):
        self.add_segment(self.n_segment[-1].position())

    def move(self):
        for segment in range(len(self.n_segment) - 1, 0, -1):
            x_position =self.n_segment[segment - 1].xcor()
            y_position = self.n_segment[segment - 1].ycor()
            self.n_segment[segment].goto(x_position, y_position)
        self.n_segment[0].forward(20)

    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)
    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)
    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)
    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)