# from turtle import Turtle
#
# class Scoreboard(Turtle):
#     def __init__(self):
#         super().__init__()
#         self.color("white")
#         self.penup()
#         self.hideturtle()
#         self.goto(0, 260)
#         self.left_score = 0
#         self.right_score = 0
#         self.update_scoreboard()
#
#     def update_scoreboard(self):
#         self.clear()
#         self.write(f"{self.left_score}  {self.right_score}", align="center", font=("Courier", 24, "normal"))
#
#     def increase_left_score(self):
#         self.left_score += 1
#         self.update_scoreboard()
#
#     def increase_right_score(self):
#         self.right_score += 1
#         self.update_scoreboard()

from turtle import Turtle


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.speed(0)
        self.l_score = 0
        self.r_score = 0
        self.goto(x=-10, y=230)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(arg=f"{self.l_score} : {self.r_score}", align="center", font=("Courier", 30, "bold"))

    def increase_l_score(self):
        self.l_score += 1
        self.update_scoreboard()

    def increase_r_score(self):
        self.r_score += 1
        self.update_scoreboard()

    def game_over(self):
        self.color("yellow")
        if self.l_score > self.r_score:
            self.goto(x=-5, y=0)
            self.write(arg=f"Game Over l_paddle win", align="center", font=("Courier", 24, "normal"))

        else:
            self.goto(x=-5, y=0)
            self.write(arg=f"Game Over r_paddle win", align="center", font=("Courier", 24, "normal"))





