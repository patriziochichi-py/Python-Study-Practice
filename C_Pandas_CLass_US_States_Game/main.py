import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
guessed_states = []
correct_guesses = 0


data = pandas.read_csv("50_states.csv")
state_list_data = data.state.to_list()

while len(guessed_states) < 50:
    player_guess = screen.textinput(title=f"{correct_guesses}/50 States Correct",
                                    prompt="Guess a State.").title()
    if player_guess == "Exit":
        missing_states = []
        for state in state_list_data:
            if state not in guessed_states:
                missing_states.append(state)
                new_data = pandas.DataFrame(missing_states)
                new_data.to_csv("States to Learn.csv")
        break
    if player_guess in state_list_data:
        guessed_states.append(player_guess)
        peppy = turtle.Turtle()
        peppy.hideturtle()
        peppy.penup()
        state_data = data[data.state == player_guess]
        peppy.goto(state_data.x.item(), state_data.y.item())
        peppy.write(player_guess)
        correct_guesses += 1








screen.exitonclick()


