import turtle

t = turtle.Turtle()
t.pencolor('green')
def square(x, y, len):
  t.penup()
  t.goto(x, y)
  t.hideturtle()
  t.pendown()
  t.goto(x+len, y)
  t.goto(x+len, y+len)
  t.goto(x, y+len)
  t.goto(x, y)
  
  if len > 10:
    t.pencolor('blue')
    square(x + 3/4 * len, y + 1/4 * len, len/2)
    t.pencolor('red')
    square(x - 1/4*len, y + 1/4 * len, len/2)



def branch (size, lvl):
  if lvl > 0:
    t.forward(size)
    t.right(30)
    t.pencolor('blue')
    branch(0.8 * size, lvl - 1)
    t.right(-60)
    t.pencolor('red')
    branch(0.8 * size, lvl - 1)
    t.right(30)
    t.forward(-size)

# Please cancel the square function getting called with hashtag on the lines below
t.goto(0, 0)
square(-100, -100, 200)


t.speed(0)
t.clear()
t.penup()
t.pencolor('black')
t.goto(0, -150)
t.pendown()
t.setheading(90)

branch(80, 10)










