from turtle import Turtle, Screen, Pen
import random

is_race_on = False

screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

y = -80
turtles = []
for color in colors:
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(color)
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y)
    turtles.append(new_turtle)
    y += 30



if user_bet:
    is_race_on = True

while is_race_on:
    
    for turtle in turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                turtle.goto(x=0, y=100)
                turtle.setheading(90)
                turtle.shapesize(5)
                turtle.write(f"      The {winning_color} turtle is the winner!")
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                turtle.goto(x=0, y=100)
                turtle.setheading(90)
                turtle.shapesize(5)
                turtle.write(f"     The {winning_color} turtle is the winner!")
                print(f"You've lost! The {winning_color} turtle is the winner!")

        random_distance = random.randint(0, 10)
        turtle.forward(random_distance)


screen.exitonclick()
