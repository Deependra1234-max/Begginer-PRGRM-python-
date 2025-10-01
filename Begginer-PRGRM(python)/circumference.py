import math
#to get the circumference of the circle by taking radius as an input from the user

radius= input("enter the radius of the cicle:")
radius= int(radius)

# let circumference=x
x= 2*radius*math.pi
print(f"the circumference of the cicle is: {round(x)}")