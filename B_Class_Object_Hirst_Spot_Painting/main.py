# import colorgram
#
# rgb_colors = []
# colors = colorgram.extract('macheneso.jpg', 25)
#
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     my_colors = (r, g, b)
#     rgb_colors.append(my_colors)

import turtle as t
import random
patty = t.Turtle()
screen = t.Screen()
color_list = [(199, 175, 117), (125, 36, 24), (169, 106, 56), (186, 158, 52), (206, 219, 210), (5, 57, 84), (222, 224, 227), (109, 67, 84), (41, 36, 35), (111, 161, 175), (20, 122, 175), (64, 153, 137), (88, 141, 55), (75, 39, 47), (9, 67, 47), (182, 97, 79), (133, 40, 43), (179, 201, 186), (206, 200, 148), (146, 173, 161), (169, 155, 159), (212, 183, 175), (35, 76, 60)]
patty.speed("fastest")
screen.colormode(255)
patty.hideturtle()

size = 225
gap = 50
dot_size = 20

for y in range(-size, size + 1, gap):
    for x in range(-size, size + 1, gap):
        patty.penup()
        patty.goto(x, y)
        patty.pendown()
        patty.dot(dot_size, random.choice(color_list))












screen.exitonclick()


