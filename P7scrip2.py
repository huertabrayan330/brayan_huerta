#brayan borrego huerta
from turtle import *
from colorsys import *

speed(0)
bgcolor("black")

h = 0
for i in range(36):
    color(hsv_to_rgb(h, 1, 1))
    h += 0.03
    circle(100)
    left(10)

hideturtle()
done()
