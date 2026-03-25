# ...existing code...
from turtle import Turtle, Screen
import random
colours=['dark green' , "olive" , "red"]
jimmy = Turtle()
jimmy.shape("turtle")
jimmy.color("saddlebrown")
user_input=int(input("up toHow many sides do you want:"))
def draw_shape(num_side):
    angle= 360/num_side
    for _ in range(num_side):
        jimmy.forward(100)
        jimmy.right(angle)
for shape_side in range(3, user_input):
    jimmy .color(random.choice(colours))
    draw_shape(shape_side)
    jimmy.speed("fastest")


screen = Screen()
screen.exitonclick()
