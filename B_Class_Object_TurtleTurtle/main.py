# from turtle import Turtle, Screen
#
# timmy = Turtle()
# print(timmy)
# timmy.shape("turtle")
# timmy.color("DeepSkyBlue", "coral")
# timmy.forward(100)
#
#
# my_screen = Screen()
# print(my_screen.canvheight)
# my_screen.exitonclick()

from prettytable import PrettyTable
shinytable = PrettyTable()
shinytable.add_column("Pokemon",["bulbasaur", "charmender", "squirtle"])
shinytable.add_column("Type", ["grass", "fire", "water"])
shinytable.align = "l"
print(shinytable)