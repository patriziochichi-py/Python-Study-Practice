from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make Your Bet", prompt="Which turtle will win the race? Enter a color: ")
y_positions = [-70, -40, -10, 20, 50, 80]
turtle_colors = ["red", "green", "blue", "yellow", "cyan", "magenta"]
all_turtles = []

is_race_ongoing = False

for turtle_index in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.speed("fastest")
    new_turtle.color(turtle_colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_positions[turtle_index])
    all_turtles.append(new_turtle)

if user_bet:
    is_race_ongoing = True


while is_race_ongoing:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_ongoing = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You got it! The {winning_color} turtle wins!")
            else:
                print(f"You lost! The {winning_color} turtle wins!")

        random_distance = random.randint(1, 10)
        turtle.forward(random_distance)






screen.exitonclick()