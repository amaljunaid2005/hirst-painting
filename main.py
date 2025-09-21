# import colorgram
# colors= colorgram.extract("hirstdots.jpg", 30)
# colors_list=[]
# for color in colors:
#     r=color.rgb.r
#     g=color.rgb.g
#     b=color.rgb.b
#     colors_list.append((r,g,b))
# print(colors_list)
import turtle
import turtle as t
from turtle import Turtle, Screen
import random
t.colormode(255)

colors_list=[(133, 164, 202), (225, 150, 101), (30, 43, 64),
(201, 136, 148), (163, 59, 49), (236, 212, 88), (44, 101, 147), (136, 181, 161), (148, 64, 72), (51, 41, 45),
 (161, 32, 29), (60, 115, 99), (59, 48, 45), (170, 29, 32), (215, 83, 73), (236, 167, 157), (230, 163, 168),
 (36, 61, 55), (15, 96, 71), (33, 60, 106), (172, 188, 219), (194, 99, 108), (106, 126, 158), (18, 83, 105),
 (175, 200, 188), (35, 150, 209)]

faroe=Turtle()
faroe.speed("fastest")

main_screen = Screen()
main_screen.setworldcoordinates(0,0,main_screen.window_width(),main_screen.window_height())

faroe.hideturtle()
for y in range(10):
    for x in range(10):
        faroe.color(random.choice(colors_list))
        faroe.pendown()
        faroe.dot(20)
        faroe.penup()
        faroe.forward(50)
    faroe.setheading(90)
    faroe.forward(50)
    faroe.setheading(180)
    faroe.forward(500)
    faroe.setheading(0)

main_screen.exitonclick()
