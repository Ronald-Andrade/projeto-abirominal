import turtle
import time
import random

tela = turtle.Screen()
tela.title("Jogo do BYRON ABYROMINAL")
tela.bgcolor("green")
tela.setup(width=600,height=600)
tela.tracer(0)

cabeca = turtle.Turtle()
cabeca.speed(0)
cabeca.shape("square")
cabeca.color ("lime")
cabeca.penup()
cabeca.goto(0,0)
cabeca.direction = "stop"

comida = turtle.Turtle()
comida.shape("circle")
comida.color("black")
comida.penup()
comida.goto(0,100)

segmentos = []

placar = turtle.Turtle()
placar.speed(0)
placar.color("pink")
placar.penup()
placar.hideturtle()
placar.goto(0, 260)
pontos = 0
placar.write("Pontuação: 0", align="center", font=("Courier",24,"normal"))

def cima():
    if cabeca.direction != "up":
        cabeca.direction = "down"
def baixo():
    if cabeca.direction != "down":
        cabeca.direction = "up"
def esquerda():
    if cabeca.direction != "right":
        cabeca.direction = "left"
def direita():
    if cabeca.direction != "left":
        cabeca.direction = "right"

def mover():
    if cabeca.direction == "up":
        y= cabeca.ycor()
        cabeca.sety(y+20)
    if cabeca.direction == "down":
        y= cabeca.ycor()
        cabeca.sety(y-20)
    if cabeca.direction == "left":
        x= cabeca.xcor()
        cabeca.sety(x - 20)
    if cabeca.direction == "right":
        x= cabeca.xcor()
        cabeca.sety(x + 20)
tela.listen()
tela.onkeypress(cima, "Up")
tela.onkeypress(baixo,"Down")
tela.onkeypress(esquerda, "Left")
tela.onkeypress(direita, "Right")

while True:
    tela.update()

    if cabeca.xcor() > 290 or cabeca.xcor() < -290 or cabeca.ycor() > 290 or cabeca.ycor() <-290:
        time.sleep(1)
        cabeca.goto(0,0)
        cabeca.direction = "stop"

        for segmento in segmentos:
            segmento.goto(1000,1000)
        segmento.clear()

        pontos = 0
        placar.clear()
        placar.write("Pontuação:{}".format(pontos),align="center",font=("Courier", 24, "normal"))

    if cabeca.distance(comida) < 20:
        x = random.randinr(-290,290)
        y = random.randinr(-290,290)
        comida.goto(x, y)

        novo_segmento = turtle.Turtle()
        novo_segmento.speed(0)
        novo_segmento.shape("Square")
        novo_segmento.color("purple")
        novo_segmento.penup()
        segmentos.append(novo_segmento)

        pontos += 1
        placar.clear()
        placar.write("Pontuação{}".format(pontos),align="center", font=("Courier", 24, "normal"))
    for index in range(len(segmentos)-1, 0, -1):
        x = segmentos[index-1].xcor()
        y= segmentos[index -1].ycor()
        segmentos[index].goto(x,y)

    if len(segmentos) > 0:
        x = cabeca.xcor()
        y = cabeca.ycor()
        segmentos[0].goto(x,y)
    mover() 

    for segmento in segmentos:
        if segmento.distance(cabeca)<20:
            time.sleep(1)
            cabeca.goto(0,0)
            cabeca.direction = "stop"

            for segmento in segmentos:
                segmento.goto(1000, 1000)
            segmentos.clear()

            pontos = 0
            placar.clear
            placar.write("Pontuação{}".format(pontos),align="center", font=("Courier", 24, "normal"))
    time.sleep(0.1)
tela.mainloop() 

        