""" Class to calculate Dart score"""
import math

def score(x_point, y_point):

    """ Function calculates the dart score by calculating the 
    hypotenuse considering the circle radius and given coordinates"""
    
    hypotenuse = math.hypot(x_point, y_point)
    if hypotenuse <= 1:
        return 10
    if hypotenuse <= 5 :
        return 5
    if hypotenuse <= 10:
        return 1
    return 0