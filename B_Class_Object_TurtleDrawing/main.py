from turtle import Turtle, Screen

ralf = Turtle()
screen = Screen()
ralf.speed("fastest")

def move_forward():
    ralf.forward(10)

def move_backward():
    ralf.backward(10)

def move_counter_clockwise():
    ralf.left(10)

def move_clockwise():
    ralf.right(10)

def clear_screen():
    ralf.home()
    ralf.clear()

screen.listen()
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backward)
screen.onkey(key="a", fun=move_counter_clockwise)
screen.onkey(key="d", fun=move_clockwise)
screen.onkey(key="c", fun=clear_screen)




screen.exitonclick()