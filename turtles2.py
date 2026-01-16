import turtle
turtle.Screen().bgcolor("Aqua")
board = turtle.Turtle()
# first triangle for star
board.forward(100) # draw base
board.penup()
board.right(150)
board.forward(50)
# second triangle for star
board.pendown()
board.right(90)
board.foward(100)
board.right(120)
board.foward(100)
turtle.done()
