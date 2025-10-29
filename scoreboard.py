from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = -1
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update()

    def game_over(self):
        self.goto(0, 0)
        self.write(f"Game Over!", False, "center", ("Arial", 20, "normal"))

    def update(self):
        self.score += 1
        self.clear()
        self.write(f"Score = {self.score}", False, "center", ("Arial",20,"normal"))

