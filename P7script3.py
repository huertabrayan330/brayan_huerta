#brayan borrego huerta
from turtle import *
from colorsys import *

speed(0)
bgcolor("black")

h = 0
for i in range(60):
    color(hsv_to_rgb(h, 1, 1))
    h += 0.02
    for j in range(5):
        forward(150)
        right(144)
    left(6)

hideturtle()
done()
