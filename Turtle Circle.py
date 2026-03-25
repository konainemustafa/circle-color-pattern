from turtle import Turtle, Screen
import turtle
jon = Turtle()
import random
turtle.colormode(255)
def rgb():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    random_colour=(r , g , b)
    return  random_colour
i = False
while not i:
    current_heading = jon.heading()
    jon.shape("turtle")
    jon.pensize(1)
    jon.speed("fastest")
    jon .color(rgb())
    jon.circle(100)
    jon.setheading(10+current_heading)



screen = Screen()
screen.exitonclick()