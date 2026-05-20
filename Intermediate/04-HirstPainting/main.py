# import colorgram

# rgb_colors = []
# colors = colorgram.extract('image.jpg', 30)

# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r, g, b)
#     rgb_colors.append(new_color)
# print(rgb_colors)

import turtle as turtle_module
import random

turtle_module.colormode(255)
leo = turtle_module.Turtle()
color_list = [(244, 233, 218), (248, 227, 238), (219, 232, 243), (120, 178, 209), (228, 244, 236), (230, 156, 84), (196, 172, 15), (214, 127, 165), (31, 115, 167), (235, 205, 93), (173, 12, 47), (215, 77, 118), (26, 143, 76), (13, 171, 207), (207, 63, 23), (18, 182, 146), (236, 75, 44), (243, 159, 188), (64, 16, 46), (12, 28, 76), (170, 52, 98), (142, 189, 166), (131, 211, 233), (70, 22, 16), (167, 19, 14), (24, 47, 130), (102, 114, 179), (246, 162, 151), (141, 215, 196), (173, 185, 223)]

leo.hideturtle()
leo.penup()
leo.speed(0) #fastest

leo.setheading(225)
leo.forward(310)
leo.setheading(0)

number_of_dots = 100
for dot_count in range(1, number_of_dots+1):
    leo.dot(20, random.choice(color_list))
    leo.forward(50)

    if dot_count % 10 == 0:
        leo.setheading(90)
        leo.forward(50)
        leo.setheading(180)
        leo.forward(500)
        leo.setheading(0)


screen = turtle_module.Screen()
screen.exitonclick()