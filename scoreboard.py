from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = -1
        self.penup()
        self.color("white")
        self.goto(0, 250)
        self.hideturtle()
        self.increase()
        self.updateScoreboard()

    def updateScoreboard(self):
        self.write(f'Score : {self.score}', align="center", font=("Arial", 9, 'normal'))

    def gameOver(self):
        self.goto(0,0)
        self.write("GAME OVER", align="center", font=("Arail", 9, "normal"))

    def increase(self):
        self.score += 1
        self.clear()
        self.updateScoreboard()


