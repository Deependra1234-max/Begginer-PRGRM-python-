#operational weight converter

weight= float(input("enter your known weight:"))
unit= input("enter the unit you know (K or L):")

if unit== "k":
    weight= weight*2.205
    unit="lbs"
    print(f"your weight is: {round(weight)}{unit}")
elif unit== "l" or unit=="L":
    weight= weight/2.205
    unit="kg"
    print(f"your weight is: {round(weight)}{unit}")
else:
    print("unit is invalid")

