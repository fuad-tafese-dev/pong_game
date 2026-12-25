# Pong Game

This is the classic Pong game, written in Python with Turtle graphics. Two players share the keyboard and bounce the ball back and forth with their paddles.

The right paddle moves with the Up and Down arrow keys, and the left paddle with W and S. The ball bounces off the top and bottom walls and off the paddles. If it passes a paddle, the other player scores a point and the ball resets.

The code is split into `paddle.py`, `ball.py`, and `scoreboard.py`, with `main.py` running the game loop. This project taught me a lot about collision detection and keeping a game running smoothly with `screen.update()`.

## How to run it

You need Python. Turtle is built in:

```
python main.py
```

Right player: Up / Down arrows. Left player: W / S.

Fuad Tafese — github.com/fuad-tafese-dev
