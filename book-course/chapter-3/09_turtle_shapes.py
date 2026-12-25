# Chapter 3.7-3.8 - drawing shapes, colors and fonts with turtle
# Run this file on your own computer; a window will open.
import turtle

turtle.pensize(3)
turtle.color("blue")
turtle.fillcolor("yellow")
turtle.begin_fill()
turtle.circle(50, steps=4)     # 4 steps on a circle -> square-like polygon
turtle.end_fill()

turtle.penup()
turtle.goto(-80, -90)
turtle.pendown()
turtle.color("red")
turtle.write("Chapter 3", font=("Arial", 16, "bold"))
turtle.hideturtle()
turtle.done()
