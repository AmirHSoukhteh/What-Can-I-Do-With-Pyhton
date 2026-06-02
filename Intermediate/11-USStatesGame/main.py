import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("U.S. State Game")

image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pd.read_csv("50_states.csv")
all_states = data.state.tolist()
guessed_state = []

while len(guessed_state) < 50:

    answer_state = screen.textinput(title=f"{len(guessed_state)}/50 States Correct", 
                                    prompt="What's state name: ").title()

    if answer_state == "Exit":
        break

    if answer_state in all_states:
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.penup()
        t.hideturtle()
        state_data = data[data.state==answer_state]

        t.goto(x=int(state_data.x), y=int(state_data.y))
        t.write(answer_state)



screen.exitonclick()