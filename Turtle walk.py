from turtle import Turtle, Screen
import turtle
import random
turtle.colormode(255)
def rgb():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    random_colour=(r , g , b)
    return  random_colour
jon = Turtle()
jon.shape("turtle")
jon.color("black")

i = False
while not i:
    angle =(0 , 90 , 180 , 270)
    jon.pensize(20)
    jon.speed("fastest")
    jon .color(rgb())
    jon.forward(random.choice(range(0,100)))
    jon.setheading(random.choice(angle))
    jon.forward(random.choice(range(0,100)))
    jon.setheading(random.choice(angle))


screen = Screen()
screen.exitonclick()