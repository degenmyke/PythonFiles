from turtle import Turtle, Screen

degen = Turtle()
screen = Screen()

def move_forward():
    degen.forward(10)

def move_backwards():
    degen.backward(10)

def turn_left():
    degen.left(10)

def turn_right():
    degen.right(10)

def clearing():
    degen.clear()
    degen.penup()
    degen.home()
    degen.pendown()

screen.listen()
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a", fun=turn_left)
screen.onkey(key="d", fun=turn_right)
screen.onkey(key="c", fun=clearing)

screen.exitonclick()
