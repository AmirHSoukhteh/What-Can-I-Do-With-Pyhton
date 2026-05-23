from turtle import Turtle

class ScoreBoard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(x=0, y=280)
        self.write(f"Score: {self.score}", align='center', font=('Arial', 10, 'normal'))