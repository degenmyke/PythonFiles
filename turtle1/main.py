from turtle import Turtle, Screen
import random

#Draws Polygon
def polyshapes(my_turtle):
    sides = 3
    while sides < 9:
        for i in range(sides):
            my_turtle.forward(100)
            my_turtle.right(360/sides)
        sides += 1

#Random coloured shapes
def random_move(my_turtle):
    colors = ["red", "orange", "yellow", "green", "blue", "indigo", "purple"]
    direction = ["yes", "no", "straight"]
    my_turtle.pensize(15)
    while True:
        my_turtle.color(random.choice(colors))
        directions = random.choice(direction)
        if directions == "yes":
            my_turtle.right(90)
            my_turtle.forward(30)
        elif directions == "straight":
            my_turtle.forward(30)
        else:
            my_turtle.left(90)
            my_turtle.forward(30)

degen = Turtle()
degen.color("black")
degen.speed(50)

# polyshapes(degen)
# random_move(degen)

screen = Screen()
screen.exitonclick()