import turtle

turtle.speed("normal")  # fast  normal  slow slowest
turtle.pencolor("darkgreen")
turtle.pensize(3)
turtle.shapesize(3)
i = 0
while i < 4:
    turtle.forward(100)
    turtle.left(90)
    i += 1

turtle.color("orange")
turtle.begin_fill()
for i in range(3):
    turtle.forward(100)
    turtle.left(360 / 3)
turtle.end_fill()
turtle.color("red")
for i in range(5):
    turtle.forward(100)
    turtle.left(360 / 5)
turtle.penup()
turtle.goto(-200, 100)
turtle.write("hello", font=("arial", 22))
turtle.hideturtle()
turtle.done()
