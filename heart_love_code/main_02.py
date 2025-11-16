import turtle

pen = turtle.Turtle()

# Defining a method to draw a curve
def curve():
    for i in range(200):
        pen.right(1)
        pen.forward(1)

# Defining method to draw a full heart
def heart():
    pen.fillcolor('red')
    pen.begin_fill()
    pen.left(140)
    pen.forward(113)
    curve()
    pen.left(120)
    curve()
    pen.forward(112)
    pen.end_fill()

# Call the heart function to draw it
heart()
pen.ht() # Hide the turtle
turtle.done() # Keep the window open until closed manually

