"""
Main module for the Pong Game.

Responsibilities:
- Initialize game objects (paddles, ball, scoreboard)
- Handle user input (keyboard controls)
- Detect collisions (ball with paddles and walls)
- Play sound effects
- Track score and determine winner
- Control the main game loop
"""
from turtle import *
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import pygame
pygame.mixer.init()

bounce_sound = pygame.mixer.Sound("assets/sounds/ball_hit_sound.mp3")

WIDTH = 800
HEIGHT = 600
MAX_POINTS = 10

screen = Screen()
screen.setup(width=WIDTH, height=HEIGHT)
screen.bgcolor("black")
screen.title("Pong Game")
screen.listen()
screen.tracer(0)

paddle1 = Paddle(5, 1, 350, 0)
paddle2 = Paddle(5, 1, -350, 0)
ball = Ball()
scoreboard = Scoreboard()

screen.onkeypress(paddle1.move_up, "Up")
screen.onkeypress(paddle1.move_down, "Down")

screen.onkeypress(paddle2.move_up, "w")
screen.onkeypress(paddle2.move_down, "s")


game_is_on = True
while game_is_on:
    screen.update() 
    ball.move()

    if ball.distance(paddle1) < 50 and ball.xcor() > 340:
        bounce_sound.play()
        ball.velocity_x *= -ball.speed_multiplier
        ball.velocity_y *= ball.speed_multiplier
        
    if ball.distance(paddle2) < 50 and ball.xcor() < -340:
        bounce_sound.play()
        ball.velocity_x *= -ball.speed_multiplier
        ball.velocity_y *= ball.speed_multiplier

    if ball.xcor() > 380:
        scoreboard.score1 += 1
        scoreboard.update_scoreboard()
        ball.reset()
       
    if ball.xcor() < -380:
        scoreboard.score2 += 1
        scoreboard.update_scoreboard()
        ball.reset()

    if scoreboard.score1 == MAX_POINTS or scoreboard.score2 == MAX_POINTS:
        game_is_on = False

scoreboard.game_over()
screen.exitonclick()