from turtle import Turtle
class Animal:
    def __init__(self):
        self.animal=Turtle()
        self.animal.shape('turtle')
        self.animal.color('red')
        self.animal.penup()
        self.animal.goto(x=-280,y=200)

    def move(self):
        self.animal.forward(150)