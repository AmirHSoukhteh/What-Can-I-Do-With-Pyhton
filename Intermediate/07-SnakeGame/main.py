from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")

starting_position = [(0, 0), (-20, 0), (-40, 0)]
turtles = []

for position in starting_position:
    new_turtle = Turtle(shape='square')
    new_turtle.color('white')
    new_turtle.goto(position)
    turtles.append(new_turtle)





screen.exitonclick()