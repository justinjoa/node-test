import turtle

screen = turtle.Screen()
screen.bgcolor("black")

star = turtle.Turtle()
star.color("gold")
star.pensize(3)
star.speed(3)

for i in range(5):
    star.forward(200)
    star.right(144)

turtle.done()
