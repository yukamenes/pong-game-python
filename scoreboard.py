from turtle import Turtle

class Scoreboard(Turtle):
    """
    A class responsible for displaying and updating the score
    for both players in the Pong game.
    """
    def __init__(self):
        """
        Initializes the scoreboard with default scores set to 0
        and prepares the turtle for writing text on the screen.
        """
        super().__init__()
        self.color("white")
        self.up()
        self.ht()
        self.score1 = 0
        self.score2 = 0
        self.update_scoreboard()
    
    def update_scoreboard(self):
        """
        Clears the previous score and redraws the updated score
        for both players on the screen.
        """
        self.clear()
        self.goto(-100, 200)
        self.write(self.score1, align="center", font=("Courier", 80, "normal"))
        self.goto(100, 200)
        self.write(self.score2, align="center", font=("Courier", 80, "normal"))
    
    def write_game_over_message(self, text):
        """
        Displays the final game result message in the center of the screen.

        :param text: The message to display (winner announcement).
        """
        self.goto(0, 0)
        self.color("green") 
        self.write(text, align="center", font=("Courier", 20, "normal"))
    
    def game_over(self):
        """
        Determines the winner based on scores and displays
        the corresponding game over message.
        """
        if self.score1 > self.score2:
            self.write_game_over_message("The left one is the winner!")
        else:
            self.write_game_over_message("The right one is the winner!")