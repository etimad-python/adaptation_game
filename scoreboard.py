from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.color('black')
        self.penup()
        self.hideturtle()
        self.goto(0,250)
        self.update_scoreboard()
    def update_scoreboard(self):
        self.clear()
        self.write(f'Score:{self.score}',align='center',font=('Arial',20,'bold'))

    def increase_score(self):
        self.score += 10
        self.update_scoreboard()

    def game_over(self,total_questions):
        self.goto(0,0)
        self.write(f'احسنت نتيجتك النهائية: {self.score}من{total_questions*10}', align='center',font=('Arial',18,'bold'))