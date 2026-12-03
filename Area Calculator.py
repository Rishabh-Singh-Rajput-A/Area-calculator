print("-"*61)
print("*"*9," Basic Area calucator","*"*9)
print("-"*61)
while True:
    print("""Press 1 to get the area of Square:---
    press 2 to get the area of circle:---
    press 3 to get the area of Rectangle:---
    press 4 to get the surface area of sphere:---
    press 5 to get the area of semicircle:---
    press 6 to get the area of triangle:---
    """)
    choice =int(input("Enter the number in between 1 to 6-------->"))
    if choice ==1:
        while True:
            side=float(input("Enter the value of side:"))
            area = side**2
            print("Area of Square is---",area)
            repeat = input("Do you want to try again with square? (yes/no) ")
            if repeat == "no" or repeat == "No":
                break
    if choice ==2:
        while True:
            radius=float(input("Enter the radius value:"))
            area = 3.141*(radius**2)
            print("Area of circle is--- ",area)
            repeat =input("Do you want to try again with circle? (yes/no)")
            if repeat == "no" or repeat == "No":
                break
    if choice ==3:
        while True:
            height= float(input("Enter the height of rectangle:"))
            breadth= float(input("Enter the breadth of rectangle:"))
            area = height*breadth
            print("Area of rectangle is---",area)
            repeat = input("Do you want to try again with rectangle? (yes/no)")
            if repeat == "no" or repeat == "No":
                break
    if choice ==4:
        while True:
            radius=float(input("Enter the radius of sphere:"))
            area = (4*3.141)*radius**2
            print("surface area of sphere is---",area)
            repeat = input("Do you want to try again with surface area of sphere? (yes/no)")
            if repeat == "no" or repeat == "No":
                break
    if choice ==5:
        while True:
            radius=float(input("Enter the radius value of semicircle:"))
            area = (3.141*radius**2)*0.5
            print("Area of semicircle is---",area)
            repeat = input("Do you want try again with semicircle? (yes/no)")
            if repeat == "no" or repeat == "No":
                break
    if choice ==6:
        while True:
            height= float(input("Enter the height of triangle:"))
            base= float(input("Enter the base of triangle:"))
            area = 0.5*height*base
            print("Area of triangle is---",area)
            repeat = input("Do you want to try again with triangle? (yes/no)")
            if repeat == "no" or repeat == "No":
                break
    repeat1 = input("do you want to repeat the menu again? (yes/no)")
    if repeat1 == "no" or repeat1 == "No":
        break
