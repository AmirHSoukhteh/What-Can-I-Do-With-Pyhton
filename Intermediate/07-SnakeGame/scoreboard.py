from turtle import Turtle

ALIGNMENT = 'center'
FONT = ('Arial', 15, 'normal')
class ScoreBoard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        with open('data.txt') as data:
            self.best_score = int(data.read())
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(x=0, y=270)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} | High Score: {self.best_score}", align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.best_score:
            self.best_score = self.score
            with open('data.txt', mode='w') as data:
                data.write(str(self.best_score))
        self.score = 0
        self.update_scoreboard()

    # def game_over(self):
    #     self.home()
    #     self.write(f"Game Over!", align=ALIGNMENT, font=FONT)

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()