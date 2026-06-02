
from turtle import Turtle, Screen


leo = Turtle()


def move_forward():
    leo.forward(10)

def move_backward():
    leo.backward(10)

def counter_clockwise():
    leo.right(10)

def clockwise():
    leo.left(10)

def clear():
    leo.clear()
    leo.penup()
    leo.home()

screen = Screen()

screen.listen()

screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backward)
screen.onkey(key="d", fun=counter_clockwise)
screen.onkey(key="a", fun=clockwise)
screen.onkey(key="c", fun=clear)

screen.exitonclick()