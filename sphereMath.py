from turtle import *
import turtle
import math
import random
turtle.Screen().bgcolor("blue")
color('white', 'white')
turtle.speed(10)
begin_fill()

r = 100
theta = 0
phi = 0
x = 0
y = 0
z = 0
a = 0
b = 0
n = 100
s = 0
o = 100

def surfaceAreaofSphere(r):
    a = 4 * 3.14 * (r * r)
    print(a)
    return a

def lengthOfVertice(numberofpoints):
    a = surfaceAreaofSphere()/numberofpoints
    return a

def numberofPoints(number):
    incrementlength = 360/x
    i = 0
    while i <= n:
        incrementarray.push
        i = i + 1
    increment_ = increment
    return increment, increment_

def returnSize(a):
    if a > 0:
        s = o/a
        s = math.atan(s)
        s = math.degrees(s)
        s = s/90
        return s

def sphereCoordinate(r, theta, phi, a, b):
    x = r * math.cos(math.radians(theta)) * math.cos(math.radians(phi))
    y = r * math.sin(math.radians(phi))
    z = r * math.sin(math.radians(theta)) * math.cos(math.radians(phi))

    print("x:" + str(x))
    print("y:" + str(y))
    print("z:" + str(z))
    print(math.sqrt((x * x) + (y * y) + (z * z)))
    print(" ")

    goto(x + a, y + b)

i = 0
while i <= n:
    sphereCoordinate(r, random.randint(0, 360), random.randint(0, 360 ), 0 , 0)
    surfaceAreaofSphere(r)
    i = i + 1

i = 0
while i <= returnSize(200)* n:
    sphereCoordinate(returnSize(200) * r, random.randint(0, 360), random.randint(0, 360 ), 150, 150)
    surfaceAreaofSphere(r)
    i = i + 1

done()
