# With this code you can get exact coordinate of where you click with mouse

import turtle

def get_mouse_click_coordinate(x, y):
    print(x, y)

turtle.onscreenclick(get_mouse_click_coordinate)
turtle.mainloop()