import turtle
drawing_board = turtle.Screen()
drawing_board.bgcolor("lightblue")
drawing_board.title("Turtle Interactive Board")

Turtle_Ins=turtle.Turtle()

Start_x = 0
Start_y = 0

Colors = ["CadetBlue1","chartreuse3","DarkGrey","burlywood1","beige"]
Color_Index = 0

def turtle_forward():
    Turtle_Ins.forward(100)
def turtle_backward():
    Turtle_Ins.backward(100)
def turtle_left():
    Turtle_Ins.left(10)
def turtle_right():
    Turtle_Ins.right(10)
def RETURN_BACK():
    Turtle_Ins.penup()
    Turtle_Ins.goto(0,0)
    Turtle_Ins.pendown()
def CLEAR_SCREEN():
    Turtle_Ins.clear()
def ClosePoligon():
    Turtle_Ins.goto(Start_x,Start_y)
def PenUp():
    Turtle_Ins.penup()
def PenDown():
    global Start_x,Start_y
    Turtle_Ins.pendown()
    Start_x,Start_y = Turtle_Ins.position()
def Change_Background():
    global Color_Index
    Color_Index = Color_Index + 1
    drawing_board.bgcolor(Colors[Color_Index % 5])
    drawing_board.title("Back Ground Color: " + Colors[Color_Index % 5])


drawing_board.listen()
drawing_board.onkey(fun=turtle_forward,key="Up")
drawing_board.onkey(fun=turtle_backward,key="Down")
drawing_board.onkey(fun=turtle_left,key="Left")
drawing_board.onkey(fun=turtle_right,key="Right")
drawing_board.onkey(fun=RETURN_BACK,key="space")
drawing_board.onkey(fun=CLEAR_SCREEN,key="BackSpace")
drawing_board.onkey(fun=ClosePoligon,key="c")
drawing_board.onkey(fun=PenUp,key="w")
drawing_board.onkey(fun=PenDown,key="q")
drawing_board.onkey(fun=Change_Background,key="h")

turtle.mainloop()