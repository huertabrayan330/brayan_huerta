#brayan borrego huerta
from turtle import *
from colorsys import *

bgcolor("black")
speed(0)
width(2)

h = 0
for i in range(36):
    color(hsv_to_rgb(h, 1, 1))
    h += 0.03
    circle(50)
    forward(30)
    left(20)

hideturtle()
done()
