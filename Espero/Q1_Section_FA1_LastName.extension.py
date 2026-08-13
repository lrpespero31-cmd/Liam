import math

x1 = float(input("Enter coordinate X: "))
y1 = float(input("Enter coordinate Y: "))
x2 = float(input("Enter coordinate X: "))
y2 = float(input("Enter coordinate Y: "))

distance = math.sqrt(math.pow(x2 - x1, 2) + math.pow(y2 - y1, 2))

print(f"The distance between the coordinates is {distance:.2f}")

#Reflection
#Using a library to code is very difficult.
#

#COMS SCI

#This program calculates the distance between two points on a coordinate plane using the distance formula. It asks the user to enter the X and Y coordinates of two points, then displays the calculated distance rounded to two decimal places.

#1.Open the program.
#2.Run the program.
#3.Enter the required values.

#Input Needed
#X-coordinate of the first point.
#Y-coordinate of the first point.
#X-coordinate of the second point.
#Y-coordinate of the second point.

#Sample Output
#Enter coordinate X: 2
#Enter coordinate Y: 3
#Enter coordinate X: 5
#Enter coordinate Y: 7
#The distance between the coordinates is 5.00