""" Class to calculate Dart score"""
import math


def score(x, y):

    """ Function calculates the dart score by calculating the 
    hypotenuse considering the circle radius and given coordinates"""
    
    hypotenuse = math.hypot(x,y)
    if hypotenuse <= 1:
        return 10
    if hypotenuse <= 5 :
        return 5
    if hypotenuse <= 10:
        return 1
    return 0