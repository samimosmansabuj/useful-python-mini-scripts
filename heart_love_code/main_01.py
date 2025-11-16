import turtle
import time

# setup screen
screen = turtle.Screen()
screen.title("Proposal Animation")
screen.bgcolor("black")
screen.setup(width=900, height=600)

# --- LEFT SIDE: boy and girl (static) ---
boy = turtle.Turtle()
boy.hideturtle()
boy.color("blue")
boy.penup()
boy.goto(-300, 0)
boy.write("👦: Will you marry me?", align="center", font=("Arial", 16, "bold"))

girl = turtle.Turtle()
girl.hideturtle()
girl.color("pink")
girl.penup()
girl.goto(-300, -40)
girl.write("👧: ...", align="center", font=("Arial", 16, "bold"))

# --- RIGHT SIDE: draw animated heart ---
heart = turtle.Turtle()
heart.color("red")
heart.pensize(3)
heart.speed(3)
heart.penup()
heart.goto(200, -100)
heart.pendown()
heart.begin_fill()

def draw_heart():
    heart.left(50)
    heart.forward(133)
    heart.circle(50, 200)
    heart.right(140)
    heart.circle(50, 200)
    heart.forward(133)

# animation: draw heart slowly
for step in range(1, 4):
    draw_heart()
    time.sleep(5)

heart.end_fill()

# final text
msg = turtle.Turtle()
msg.hideturtle()
msg.color("white")
msg.penup()
msg.goto(200, 150)
msg.write("💍 Coding and You until Death 💖", align="center", font=("Arial", 18, "bold"))

screen.mainloop()
