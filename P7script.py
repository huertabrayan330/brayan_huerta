#brayan borrego huerta
from turtle import *
from colorsys import *

speed(0)
bgcolor("black")

h = 0
for i in range(100):
    color(hsv_to_rgb(h, 1, 1))
    h += 0.01
    forward(i * 2)
    left(59)

hideturtle()
done()
