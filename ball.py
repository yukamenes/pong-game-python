from turtle import Turtle

class Ball(Turtle):
    """
    Represents the ball in the Pong game.

    Handles:
    - Movement in both X and Y directions
    - Collisions with walls
    - Dynamic speed increase
    - Color change based on current speed
    - Resetting position after scoring
    """
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.up()
        self.goto(0,0)
        self.velocity_x = 0.3
        self.velocity_y = 0.3
        self.speed_multiplier = 1.05

    def move(self):
        """
        Updates the ball's position based on its velocity.

        - Moves the ball each frame
        - Reverses vertical direction when hitting top/bottom walls
        - Dynamically changes the ball color depending on its speed
        """
        self.setx(self.xcor() + self.velocity_x)
        self.sety(self.ycor() + self.velocity_y)

        if self.ycor() > 280 or self.ycor() < -280:
            self.velocity_y *= -1
        
        speed = (self.velocity_x**2 + self.velocity_y**2) ** 0.5

        if speed < 0.5:
            self.color("white")
        elif speed < 1:
            self.color("yellow")
        elif speed < 1.5:
            self.color("orange")
        else:
            self.color("red")

    def reset(self):
        """
        Resets the ball to the center of the screen.

        - Reverses horizontal direction
        - Resets speed to the initial value
        """
        self.goto(0,0)
        if self.velocity_x > 0:
            self.velocity_x = -0.3
        else:
            self.velocity_x = 0.3
        self.velocity_y = 0.3
    
        