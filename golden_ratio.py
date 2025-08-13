from turtle import Turtle,Screen
import math
phi=(1+5**(1/2))/2
s=Screen()
t=Turtle()
t.speed(100)
t.penup()
t.left(180)
t.goto(10,0)

tur=phi

aci=360*tur
radyan1=aci*math.pi*2/360
radyan=0
a=10
while True:
    radyan += radyan1
    x = a * math.cos(radyan)
    y = a * math.sin(radyan)
    t.setposition(x,y)
    t.pendown()
    t.begin_fill()
    t.circle(5)
    t.end_fill()
    t.penup()
    a+=2


s.exitonclick()
