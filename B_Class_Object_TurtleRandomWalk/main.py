import turtle as t
import random

patty = t.Turtle()
t.colormode(255)
patty.speed(0)
number_of_circles = 100
angle = 360 / number_of_circles

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    random_color = (r, g, b)
    return random_color

for _ in range(number_of_circles):
    patty.color(random_color())
    patty.circle(100)
    patty.left(angle)









screen = t.Screen()
screen.exitonclick()