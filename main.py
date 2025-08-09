# from turtle import Screen
# from paddle import Paddle
# from ball import Ball
# from scoreboard import Scoreboard
# import time
#
# screen = Screen()
# screen.setup(width=800, height=600)
# screen.bgcolor("black")
# screen.title("Pong")
# screen.tracer(0)
#
# left_paddle = Paddle((-350, 0))
# right_paddle = Paddle((350, 0))
# ball = Ball()
# scoreboard = Scoreboard()
#
# screen.listen()
# screen.onkey(left_paddle.go_up, "w")
# screen.onkey(left_paddle.go_down, "s")
# screen.onkey(right_paddle.go_up, "Up")
# screen.onkey(right_paddle.go_down, "Down")
#
# # Main game loop
# game_is_on = True
# while game_is_on:
#     screen.update()
#     time.sleep(0.1)
#     ball.move()
#
#     # Detect collision with the top or bottom walls
#     if ball.ycor() > 285 or ball.ycor() < -285:
#         ball.bounce_y()
#
#     # Detect collision with paddles
#     if (ball.distance(right_paddle) < 50 and ball.xcor() > 320) or (
#             ball.distance(left_paddle) < 50 and ball.xcor() < -320):
#         ball.bounce_x()
#
#     # Detect if the ball missed the right paddle
#     if ball.xcor() > 380:
#         scoreboard.increase_left_score()
#         ball.reset_position()
#
#     # Detect if the ball missed the left paddle
#     if ball.xcor() < -380:
#         scoreboard.increase_right_score()
#         ball.reset_position()
#
# screen.exitonclick()

from paddle import Paddle
from turtle import Screen, Turtle
from ball import Ball
from scoreboard import ScoreBoard
screen = Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("Pong Game")
# screen.tracer(0)
l_paddle = Paddle(-350, 0)
r_paddle = Paddle(350, 0)
ball = Ball()
scoreboard = ScoreBoard()

screen.listen()
screen.onkey(key="Up", fun=r_paddle.up)
screen.onkey(key="Down", fun=r_paddle.down)
screen.onkey(key="w", fun=l_paddle.up)
screen.onkey(key="s", fun=l_paddle.down)

game_is_on = True
while game_is_on:
    ball.move()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()
        ball.increase_speed()
    if ball.xcor() > 380:
        ball.restart()
        scoreboard.increase_l_score()
    if ball.xcor() < -380:
        ball.restart()
        scoreboard.increase_r_score()
    if scoreboard.l_score == 10 or scoreboard.r_score == 10:
        game_is_on = False
        scoreboard.game_over()





screen.exitonclick()

