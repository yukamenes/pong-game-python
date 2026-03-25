from turtle import *

class Paddle(Turtle):
    """
    Represents a paddle controlled by a player.
    Handles movement and positioning.
    """
    def __init__(self, width, height, x_pos, y_pos):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.turtlesize(stretch_wid=width, stretch_len=height)
        self.up()
        self.setpos(x=x_pos, y = y_pos)
        self.speed = 20

    def move_up(self):
        """
        Moves the paddle upwards by a fixed amount.
        """
        self.sety(self.ycor() + self.speed)

    def move_down(self):
        """
        Moves the paddle downwards by a fixed amount.
        """
        self.sety(self.ycor() - self.speed)


