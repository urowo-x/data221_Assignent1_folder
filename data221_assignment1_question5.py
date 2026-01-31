import math
def circleAreaCoverage(radiusOfCircle1, radiusOfCircle2):
    #check radius value type
    try :
        radiusOfCircle1 = int(input("Enter a positive integer for the radius of circle one: "))
        radiusOfCircle2 = int(input("Enter a positive integer for the radius of circle two: "))
        if radiusOfCircle1 > 0 and radiusOfCircle2 > 0:
            print("radius 1 is: ",radiusOfCircle1,";","radius 2 is: ",radiusOfCircle2)
            area_circle_1 = math.pi * (radiusOfCircle1 ** 2)
            area_circle_2 = math.pi * (radiusOfCircle2 ** 2)
            if area_circle_1 >= area_circle_2:
                percentage = (area_circle_2 / area_circle_1) * 100
                print(percentage,"%")
            elif area_circle_2 >= area_circle_1:
                percentage = (area_circle_1 / area_circle_2) * 100
                print(percentage, "%")
        else:
            print('Error, value must be positive')
    except ValueError:
        print("Error, all value must be integer")
radiusOfCircle1 = 0
radiusOfCircle2 = 0
circleAreaCoverage(radiusOfCircle1,radiusOfCircle2)