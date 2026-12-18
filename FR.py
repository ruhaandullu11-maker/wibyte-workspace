import turtle

t = turtle.Turtle()




def branch(sz, level):
  if level > 0:
    t.forward(sz)
    t.right(30)
    branch(0.8*sz, level -1)
    t.right(-60)
    branch(0.8*sz, level -1)
    t.right(30)
    t.forward(-sz)

# Calling the functions

t.goto(0, 0)
square(-100, -100, 200)

input()
t.speed(0)
t.clear()
t.penup()
t.goto(0, -150)
t.pendown()
t.setheading(90)

branch(80, 10)