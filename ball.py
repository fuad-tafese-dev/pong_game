# from turtle import Turtle
#
# class Ball(Turtle):
#     def __init__(self):
#         super().__init__()
#         self.shape("circle")
#         self.color("white")
#         self.shapesize(stretch_wid=1, stretch_len=1)
#         self.penup()
#         self.speed("fastest")
#         self.x_move = 10  # X-direction movement step
#         self.y_move = 10  # Y-direction movement step
#
#     def move(self):
#         new_x = self.xcor() + self.x_move
#         new_y = self.ycor() + self.y_move
#         self.goto(new_x, new_y)
#
#     def bounce_y(self):
#         self.y_move *= -1
#
#     def bounce_x(self):
#         self.x_move *= -1
#         self.increase_speed()  # Increase speed after hitting a paddle
#
#     def increase_speed(self):
#         self.x_move *= 1.1  # Increase X direction speed by 10%
#         self.y_move *= 1.1  # Increase Y direction speed by 10%
#
#     def reset_position(self):
#         print("Resetting position...")
#         self.goto(0, 0)
#         self.bounce_x()  # Start moving in the opposite direction after reset
#         print(f"New position: {self.xcor()}, {self.ycor()}")

import random
from turtle import Turtle


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.y_move = 2
        self.x_move = 2
        self.penup()

    def move(self):
        old_y_cor = self.ycor()
        old_x_cor = self.xcor()
        new_y_cor = old_y_cor + self.y_move
        new_x_cor = old_x_cor + self.x_move
        self.goto(new_x_cor, new_y_cor)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1

    def restart(self):
        self.goto(0, 0)
        self.bounce_x()

    def increase_speed(self):
        self.x_move *= 1.01
        self.y_move *= 1.01
