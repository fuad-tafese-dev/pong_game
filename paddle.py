# from turtle import Turtle
#
#
# class Paddle(Turtle):
#     def __init__(self, position):
#         super().__init__()
#         self.shape("square")
#         self.color("white")
#         self.shapesize(stretch_wid=5, stretch_len=1)
#         self.penup()
#         self.goto(position)
#
#     def go_up(self):
#         new_y = self.ycor() + 20
#         self.goto(self.xcor(), new_y)
#
#     def go_down(self):
#         new_y = self.ycor() - 20
#         self.goto(self.xcor(), new_y)
#
#
from turtle import Turtle


class Paddle(Turtle):
    def __init__(self,x, y):
        super().__init__()
        self.goto(x, y)
        self.color("white")
        self.shape("square")
        self.penup()
        self.shapesize(stretch_wid=5, stretch_len=1)

    def up(self):
        old_y_cor = self.ycor()
        old_x_cor = self.xcor()
        new_y_cor = old_y_cor + 10
        self.goto(old_x_cor, new_y_cor)

    def down(self):
        old_y_cor = self.ycor()
        old_x_cor = self.xcor()
        new_y_cor = old_y_cor - 10
        self.goto(old_x_cor, new_y_cor)





