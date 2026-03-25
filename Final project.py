
from turtle import Turtle, Screen

import turtle
import random
colour_list=[(237, 221, 110), (19, 110, 193), (224, 61, 94), (226, 151, 89),
              (119, 153, 209), (216, 127, 162), (143, 89, 46), (33, 196, 118), 
              (149, 179, 16), (103, 106, 195), (200, 13, 34), (233, 57, 46), (242, 154, 185), 
              (113, 193, 149), (189, 48, 82), (17, 183, 210), (145, 225, 173), (34, 52, 118), 
              (134, 217, 235), (234, 172, 157), (197, 214, 5), (33, 37, 80), (8, 156, 117), 
              (172, 176, 227), (86, 30, 34), (83, 33, 31), (254, 4, 46), (202, 18, 14),
                (67, 74, 47)]
turtle.colormode(255)
jon = Turtle()
jon.shape("turtle")
jon.penup()
jon.hideturtle()
jon.setheading(215)
jon.forward(300)
jon.setheading(0)
jon.speed("fastest")
number_of_dots= 100
for dot_count in range(1, number_of_dots+1):
  jon.dot(20,random.choice(colour_list))
  jon.forward(50)
  if dot_count%10==0:
    jon.left(90)
    jon.forward(50)
    jon.left(90)
    jon.forward(500)
    jon.setheading(0)



screen = Screen()
screen.exitonclick()